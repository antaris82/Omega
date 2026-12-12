"""Count expanded PE monomials; fail closed outside the supported grammar.
Resource heuristic only, not a proof or a bound on kernel time/memory.
"""
import argparse
import re
from pathlib import Path


class Unsupported(ValueError):
    pass


TOKEN = re.compile(r'[A-Za-z_][\w.]*|[()+*\-]')
TREE_CONSTANTS = {'TreeN.zero', 'TreeN.one', 'TreeN.two'}


def tokens(s):
    ts = TOKEN.findall(s)
    if re.sub(r'\s+', '', s) != ''.join(ts):
        raise Unsupported(f'unsupported token in {s!r}')
    return ts


def count_expr(s, env):
    ts = tokens(s)
    pos = 0

    def take():
        nonlocal pos
        if pos == len(ts):
            raise Unsupported('unexpected end of expression')
        t = ts[pos]
        pos += 1
        return t

    def expect(t):
        got = take()
        if got != t:
            raise Unsupported(f'expected {t!r}, got {got!r}')

    def tree():
        t = take()
        if t == '(':
            tree()
            expect(')')
        elif t == 'TreeN.succ':
            tree()
        elif t not in TREE_CONSTANTS:
            raise Unsupported(f'unsupported variable index {t!r}')

    def atom():
        t = take()
        if t == '-':
            return atom()
        if t == '(':
            n = expr()
            expect(')')
            return n
        if t == 'PE.var':
            tree()
            return 1
        if t not in env:
            raise Unsupported(f'unknown PE atom {t!r}')
        return env[t]

    def term():
        n = atom()
        while pos < len(ts) and ts[pos] == '*':
            take()
            n *= atom()
        return n

    def expr():
        n = term()
        while pos < len(ts) and ts[pos] == '+':
            take()
            n += term()
        return n

    n = expr()
    if pos != len(ts):
        raise Unsupported(f'unparsed tokens: {ts[pos:]}')
    return n


def argument(s):
    s = s.lstrip()
    if not s:
        raise Unsupported('missing polyCheck argument')
    if s[0] != '(':
        m = re.match(r'[A-Za-z_][\w.]*', s)
        if not m or m[0] == 'PE.var':
            raise Unsupported(f'unsupported bare argument: {s[:80]!r}')
        return m[0], s[m.end():]
    depth = 0
    for i, c in enumerate(s):
        depth += (c == '(') - (c == ')')
        if not depth:
            return s[:i+1], s[i+1:]
    raise Unsupported('unclosed polyCheck argument')


def counts(source):
    env = {'PE.one': 1, 'PE.zero': 0}
    events = re.finditer(r'(?m)^\s*(?:private )?def (\w+) : PE := ([^\n]+)|\bpolyCheck\s+', source)
    results = []
    for m in events:
        if m[1]:
            env[m[1]] = count_expr(m[2], env)
        else:
            a, rest = argument(source[m.end():])
            b, rest = argument(rest)
            if not re.match(r'\s*=\s*true\b', rest):
                raise Unsupported(f'expected polyCheck equality to true: {rest[:80]!r}')
            results.append((count_expr(a, env), count_expr(b, env)))
    if not results:
        raise Unsupported('no polyCheck certificates found')
    return results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('paths', nargs='+', type=Path)
    p.add_argument('--threshold', type=int, default=512)
    a = p.parse_args()
    total = 0
    for path in a.paths:
        try:
            cs = counts(path.read_text())
        except (Unsupported, OSError, RecursionError) as e:
            p.exit(2, f'UNSUPPORTED {path}: {e}\n')
        for left, right in cs:
            total += 1
            print(f'{path.name}: {left} + {right} = {left+right} expanded monomials')
            if left + right > a.threshold:
                p.exit(1, f'REVIEW {path}: {left+right} exceeds {a.threshold}\n')
    print(f'PASS: {total} certificates in {len(a.paths)} files within threshold {a.threshold}')


if __name__ == '__main__':
    main()
