from pathlib import Path
import ast,re
import sympy as S
src=Path(__file__).with_name('R226_P55SpectralProjectorLaws.lean').read_text()

def eval_expr(s):
 s=re.sub(r'vv i(\d+)',r'v\1',s).replace('PE.zero','0').replace('PE.one','1')
 def walk(n):
  if isinstance(n,ast.Constant) and n.value in (0,1):return S.Integer(n.value)
  if isinstance(n,ast.Name) and re.fullmatch(r'v\d+',n.id):return S.Symbol(n.id)
  if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub):return -walk(n.operand)
  if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Add):return walk(n.left)+walk(n.right)
  if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Mult):return walk(n.left)*walk(n.right)
  raise ValueError(ast.dump(n))
 return walk(ast.parse(s.strip(),mode='eval').body)

def split_args(s):
 s=s.strip();assert s.startswith('(')
 depth=0
 for k,ch in enumerate(s):
  if ch=='(':depth+=1
  if ch==')':
   depth-=1
   if depth==0:return s[:k+1],s[k+1:].strip()
 raise ValueError(s)

rows=re.findall(r'^private theorem (\w+) : polyCheck (.*?) = true := by decide \+kernel$',src,re.M)
assert len(rows)==64 and len({n for n,_ in rows})==64
for name,args in rows:
 l,r=split_args(args)
 assert S.expand(eval_expr(l)-eval_expr(r))==0,name
# Negative control: perturb one identity by a constant; must fail the same checker.
l,r=split_args(rows[0][1]);assert S.expand(eval_expr(l)-eval_expr('('+r+'+PE.one)'))!=0
print('EXACT PASS 64 source polynomial identities; negative control rejected; not a Lean kernel test')
