"""Count expanded monomials in the PE expression subset used by this round.
This is a resource heuristic, not a proof or a bound on kernel memory.
Unsupported syntax fails closed; no claim about other certificate forms.
"""
import re, sys
from pathlib import Path

def counts(source):
    env={'PE.one':1,'PE.zero':0}
    def parse(s):
        tokens=re.findall(r'PE\.var\s+TreeN\.\w+|[\w.]+|[()+*\-]',s)
        assert re.sub(r'\s+','',s)==re.sub(r'\s+','',''.join(tokens)),s
        pos=0
        def atom():
            nonlocal pos
            t=tokens[pos];pos+=1
            if t=='-': return atom()
            if t=='(':
                x=expr();assert tokens[pos]==')';pos+=1;return x
            if t.startswith('PE.var '): return 1
            return env[t]
        def term():
            nonlocal pos
            x=atom()
            while pos<len(tokens) and tokens[pos]=='*': pos+=1;x*=atom()
            return x
        def expr():
            nonlocal pos
            x=term()
            while pos<len(tokens) and tokens[pos]=='+': pos+=1;x+=term()
            return x
        x=expr();assert pos==len(tokens),s;return x
    def argument(s):
        s=s.lstrip()
        if s[0]!='(':
            m=re.match(r'[\w.]+',s);return m[0],s[m.end():]
        depth=0
        for i,c in enumerate(s):
            depth+=(c=='(')-(c==')')
            if not depth:return s[:i+1],s[i+1:]
        raise ValueError(s)
    results=[]
    # Join continuation lines in the restricted certificate declarations.
    source=re.sub(r'(polyCheck[^\n]*)(\n[ \t]+)(?!polyCheck)',r'\1 ',source)
    for line in source.splitlines():
        m=re.match(r'private def (\w+) : PE := (.*)',line)
        if m: env[m[1]]=parse(m[2])
        if re.search(r'\bpolyCheck\s',line):
            a,r=argument(line.split('polyCheck ',1)[1]);b,r=argument(r)
            assert r.strip().startswith('= true'),line
            results.append((parse(a),parse(b)))
    return results
if __name__=='__main__':
    for path in sys.argv[1:]:
        for a,b in counts(Path(path).read_text()):
            print(f'{Path(path).name}: {a} + {b} = {a+b} expanded monomials')
            assert a+b<=512,'Review certificate size before kernel execution'
    print('PASS: supported certificate forms within heuristic threshold 512')
