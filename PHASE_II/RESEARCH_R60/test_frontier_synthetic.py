#!/usr/bin/env python3
"""Small exact DAG checks; does not test the Lean kernel or R59 export."""
from collections import deque

def descendants_of_user(node, dependencies):
    return {x for x, ds in dependencies.items() if node in ds}

def frontier(members, dependencies):
    for x in members:
        todo=deque(descendants_of_user(x, dependencies)); seen=set()
        while todo:
            y=todo.popleft()
            if y in seen:continue
            seen.add(y)
            if y in members:break
            todo.extend(descendants_of_user(y,dependencies)-seen)
        else:yield x

# A -> B -> C means A depends on B and B on C. A is the unique maximal
# result, irrespective of whether the middle lemma is a thread member.
d={'A':{'B'},'B':{'C'},'D':{'C'},'E':set()}
assert set(frontier({'A','C'},d))=={'A'}
assert set(frontier({'A','D','C'},d))=={'A','D'}
assert set(frontier({'A','D','C','E'},d))=={'A','D','E'}
# A genuine end of a development can lose frontier status when extended.
d['F']={'A'}
assert set(frontier({'A','C','F'},d))=={'F'}
# A shared primitive is a crossing, not proof of identification of A and D.
assert 'D' not in set(descendants_of_user('A',d))
print('PASS 5 synthetic endpoint/branch/extension checks (no Lean)')
