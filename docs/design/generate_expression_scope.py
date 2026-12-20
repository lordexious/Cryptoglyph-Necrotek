"""NAMNS A3/B3 candidate scope syntax, exact arithmetic parser and renderer.
No eval, no live-app changes. Run from any directory with Python 3."""
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree as ET
import re
from generate_quadrant_operators import (chain,placed,head,OPS,STYLE,GAP,LIFT)
from generate_design import rect,t,line
from generate_enclosed import path,STROKE,R,INK,MUTED,ACCENT,CARD,BORDER
from generate_math_notation import group_start
from generate_multistate import MAX

OUT=Path(__file__).resolve().parent
TOKEN=re.compile(r'\s*(root\b|[0-9]+|[+\-*/^()=<>])')
NORMAL=str.maketrans({'×':'*','÷':'/','−':'-'})
PREC={'equal':0,'less':0,'greater':0,'add':1,'subtract':1,'multiply':2,'divide':2,'power':3,'root':3}
OPS_FROM_TOKEN={'+':'add','-':'subtract','*':'multiply','/':'divide','^':'power','root':'root','=':'equal','<':'less','>':'greater'}
TOKENS_FROM_OP={v:k for k,v in OPS_FROM_TOKEN.items()}
SCOPE_X=2.72
SCOPE_LIP=.25
SCOPE_PAD=.50
MAX_BITS=4096

@dataclass(frozen=True)
class Integer:
    value:int
@dataclass(frozen=True)
class Binary:
    op:str
    left:object
    right:object
@dataclass(frozen=True)
class Group:
    value:object

def tokenize(text):
    if not isinstance(text,str) or not text.strip() or len(text)>1024:raise ValueError('Invalid or oversized expression')
    text=text.translate(NORMAL).strip()
    tokens=[];i=0
    while i<len(text):
        m=TOKEN.match(text,i)
        if not m:raise ValueError(f'Unsupported input at {text[i:i+10]!r}')
        tokens.append(m.group(1));i=m.end()
    if len(tokens)>256:raise ValueError('Too many tokens')
    return tokens

class Parser:
    def __init__(self,text):self.tokens=tokenize(text);self.i=0
    def peek(self):return self.tokens[self.i] if self.i<len(self.tokens) else None
    def take(self):
        s=self.peek()
        if s is None:raise ValueError('Unexpected end')
        self.i+=1;return s
    def atom(self):
        s=self.take()
        if s=='(':
            node=self.sum()
            if self.take()!=')':raise ValueError('Expected closing parenthesis')
            return Group(node)
        neg=s=='-'
        if neg:s=self.take()
        if not s.isascii() or not s.isdigit():raise ValueError('Expected integer literal; unary minus on a group is not yet supported')
        v=int(s)
        if v>MAX:raise ValueError('Literal exceeds unsigned 64-bit magnitude')
        return Integer(-v if neg else v)
    def power(self):
        left=self.atom()
        if self.peek() not in ('^','root'):return left
        op=OPS_FROM_TOKEN[self.take()]
        if isinstance(left,Integer) and left.value<0:
            raise ValueError('Parenthesize a negative base or radicand to declare its scope')
        right=self.power()
        if isinstance(right,Binary) and right.op in ('power','root') and (op=='root' or right.op=='root'):
            raise ValueError('Group a root combined with another root or power explicitly')
        return Binary(op,left,right)
    def product(self):
        left=self.power()
        while self.peek() in ('*','/'):
            op=OPS_FROM_TOKEN[self.take()];left=Binary(op,left,self.power())
        return left
    def sum(self):
        left=self.product()
        while self.peek() in ('+','-'):
            op=OPS_FROM_TOKEN[self.take()];left=Binary(op,left,self.product())
        return left
    def parse(self):
        left=self.sum()
        if self.peek() in ('=','<','>'):
            op=OPS_FROM_TOKEN[self.take()];left=Binary(op,left,self.sum())
        if self.peek() is not None:raise ValueError('Unexpected token; only one top-level relation is permitted')
        return strip(left)

def strip(node):
    if isinstance(node,Group):return strip(node.value)
    if isinstance(node,Binary):return Binary(node.op,strip(node.left),strip(node.right))
    return node

def parse(text):
    try:return Parser(text).parse()
    except RecursionError as e:raise ValueError('Expression nesting too deep') from e

def needs_scope(child,parent,side):
    if parent is None:return False
    if isinstance(child,Integer):
        return child.value<0 and side=='left' and parent in ('power','root')
    a,b=PREC[child.op],PREC[parent]
    if a!=b:return a<b
    if parent=='root' or child.op=='root':return True
    if parent=='power':return side=='left'
    # Left-associative series: retain grouping on the right even if arithmetic
    # happens to be associative for particular exact values.
    return side=='right'

def layout(ast):
    """Emit linear operands + only tree-preserving necessary scope intervals."""
    entries=[];scopes=[]
    def visit(node,incoming,depth,parent=None,side=None):
        needed=needs_scope(node,parent,side)
        if needed:
            depth+=1
            if depth>2:raise ValueError('Narrow A3/B3 profile supports at most two nested scope lanes')
        start=len(entries)
        if isinstance(node,Integer):
            entries.append((node.value,incoming))
        else:
            visit(node.left,incoming,depth,node.op,'left')
            visit(node.right,node.op,depth,node.op,'right')
        if needed:scopes.append((start,len(entries)-1,depth))
    visit(ast,None,0)
    return entries,sorted(scopes,key=lambda s:(s[0],-s[1],s[2]))

def reconstruct(entries,scopes):
    """Recover canonical source from the emitted structural stream and intervals."""
    out=[]
    for i,(v,op) in enumerate(entries):
        if i:
            if op not in TOKENS_FROM_OP:raise ValueError('Missing operator')
            out.append(TOKENS_FROM_OP[op])
        else:
            if op is not None:raise ValueError('Unexpected first operator')
        out.extend('(' for s,e,d in sorted(scopes,key=lambda x:x[2]) if s==i)
        out.append(str(v))
        out.extend(')' for s,e,d in sorted(scopes,key=lambda x:-x[2]) if e==i)
    return ' '.join(out)

def bounded(v):
    if max(abs(v.numerator).bit_length(),v.denominator.bit_length())>MAX_BITS:
        raise ValueError('Exact rational intermediate exceeds the experimental 4096-bit limit')
    return v

def nth_root(n,k):
    if n<0:
        if k%2==0:raise ValueError('Even root of negative rational')
        return -nth_root(-n,k)
    if n in (0,1):return n
    lo,hi=0,1<<((n.bit_length()+k-1)//k)
    while lo<=hi:
        m=(lo+hi)//2;p=m**k
        if p==n:return m
        if p<n:lo=m+1
        else:hi=m-1
    raise ValueError('Root is not an exact rational; no approximation is made')

def evaluate(node):
    if isinstance(node,Integer):return Fraction(node.value)
    a,b=evaluate(node.left),evaluate(node.right)
    f=node.op
    if type(a)is bool or type(b)is bool:raise ValueError('Relations are not arithmetic operands')
    if f=='equal':return a==b
    if f=='less':return a<b
    if f=='greater':return a>b
    if f=='add':return bounded(a+b)
    if f=='subtract':return bounded(a-b)
    if f=='multiply':return bounded(a*b)
    if f=='divide':
        if b==0:raise ValueError('Division by zero')
        return bounded(a/b)
    if f=='power':
        if b.denominator!=1 or abs(b.numerator)>1024:raise ValueError('Exact evaluator accepts integer exponent magnitude <= 1024')
        n=b.numerator
        if not a and n<=0:raise ValueError('Undefined zero power')
        if max(abs(a.numerator).bit_length(),a.denominator.bit_length())*abs(n)>MAX_BITS:
            raise ValueError('Power exceeds experiment limit')
        return bounded(a**n)
    if f=='root':
        if b.denominator!=1 or not 1<=b.numerator<=64:raise ValueError('Root index must be an integer 1–64')
        return Fraction(nth_root(a.numerator,b.numerator),nth_root(a.denominator,b.numerator))
    raise ValueError('Unknown operator')

def rail(family,start,end,depth):
    # Shared open scope contour in both styles. Alternate side by nesting level.
    # All scope features are detached from the central link and cradle.
    if depth not in (1,2):raise ValueError('Unsupported scope level')
    side=-1 if depth==1 else 1
    x=side*SCOPE_X;tip=side*(SCOPE_X-SCOPE_LIP)
    y0=start-SCOPE_PAD;y1=end+SCOPE_PAD
    return path(f'M{tip:.6f} {y0:.6f} H{x:.6f} V{y1:.6f} H{tip:.6f}')

def render(family,ast):
    entries,scopes=layout(ast)
    payload,positions,h=chain(family,entries)
    rails=[group_start()]
    for s,e,d in scopes:
        top=positions[s][0];end=positions[e][0]+positions[e][1]
        rails.append(rail(family,top,end,d))
    rails.append('</g>')
    top=min([0]+[positions[s][0]-SCOPE_PAD for s,e,d in scopes])
    bottom=max([h]+[positions[e][0]+positions[e][1]+SCOPE_PAD for s,e,d in scopes])
    return payload+''.join(rails),positions,scopes,top,bottom

def test():
    examples={
        '2+3*4=14':True,'(2+3)*4=20':True,'2*(3+4)=14':True,
        '24/6/2=2':True,'24/(6/2)=8':True,
        '1/2+3/4=5/4':True,'1/(2+3)=1/5':True,'(1/2)/(3/4)=2/3':True,
        '2*(3+4*(5+1))=54':True,'2^3^2=512':True,'(2^3)^2=64':True,
        '(-2)^2=4':True,'2^-3=1/8':True,'81 root 2=9':True,'(-8) root 3=-2':True,
        '0-(2^2)=-4':True,'19<20':True,'20>40':False,
        '2+(3+4)':Fraction(9),'2+(3*4)':Fraction(14),'(-3)/8':Fraction(-3,8),
        '2*(3+(4+5))':Fraction(24),'4*(2+3)*5':Fraction(100),
        '256+65535':Fraction(65791),'1 root 1':Fraction(1),'(1/4) root 2':Fraction(1,2),
        '2^(3 root 3)':None, # parse and render, exact evaluator rejects irrational root
    }
    rounds=0
    for expression,want in examples.items():
        ast=parse(expression);entries,scopes=layout(ast)
        assert parse(reconstruct(entries,scopes))==ast,(expression,entries,scopes)
        if want is not None:assert evaluate(ast)==want,expression
        else:
            try:evaluate(ast)
            except ValueError:pass
            else:raise AssertionError('Expected irrational result')
        for f in ('A','B'):
            svg,*_=render(f,ast)
            ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg">'+svg+'</svg>')
            rounds+=1
    for expression in ('','1.2','2 3','2(3)','2+','(2+3','2=2=2','-2^2','2^3 root 2','-(2+3)','18446744073709551616','1e2'):
        try:parse(expression)
        except ValueError:pass
        else:raise AssertionError('Invalid source accepted '+expression)
    for expression in ('1/0','0^0','2 root 2','2^1025','(-4) root 2','2^(1/2)'):
        try:evaluate(parse(expression))
        except ValueError:pass
        else:raise AssertionError('Unsupported domain accepted '+expression)
    try:layout(parse('2*(3+4*(5+6*(7+8)))'))
    except ValueError:pass
    else:raise AssertionError('Over-deep narrow scope accepted')
    assert layout(parse('2+(3*4)'))[1]==[]
    assert layout(parse('(2+3)*4'))[1]==[(0,1,1)]
    assert layout(parse('2*(3+4*(5+1))'))[1]==[(1,4,1),(3,4,2)]
    assert SCOPE_X-SCOPE_LIP-2.15-STROKE>=.12
    assert GAP-2*SCOPE_PAD-STROKE>=.12-1e-8
    print(f'{len(examples)} tree-preserving reconstruction cases, {rounds} SVG expression renders; malformed input, exact arithmetic domains, two-lane limit and clearances checked.')

def expr_card(out,f,expression,x,y,w,h,u,title=None):
    ast=parse(expression);content,positions,scopes,top,bottom=render(f,ast)
    cx=x+w*.42;gy=y+75+SCOPE_PAD*u
    assert gy+bottom*u<y+h-15,(expression,gy+bottom*u,y+h)
    out += [rect(x,y,w,h,CARD,BORDER,13),t(x+18,y+31,title or expression,19,700,INK),
            t(x+18,y+56,STYLE[f],14,400,MUTED),placed(content,cx,gy,u)]
    for p,nh,v,op,m in positions:
        label=(OPS[op][1]+' ' if op else '')+str(v)
        out.append(t(cx+3.05*u,gy+(p+R)*u+5,label,13,400,ACCENT))
    return out

def precedence():
    w,h=1370,745
    out=head(w,h,'Precedence without redundant geometry','The presence of a single detached scope rail changes the grouping; unchanged payloads and arithmetic cradles remain aligned.')
    for i,(f,expr) in enumerate([('A','2+3*4=14'),('A','(2+3)*4=20'),('B','2+3*4=14'),('B','(2+3)*4=20')]):
        expr_card(out,f,expr,52+i*318,167,301,540,24,expr.replace('*',' × ').replace('+',' + ').replace('=',' = '))
    return ''.join(out)+'</svg>'

def fraction_study():
    w,h=1370,880
    out=head(w,h,'Fractions are exact division','No special fractional enclosure. Ordinary precedence handles independent ratios; a scope rail changes the denominator when needed.')
    for i,(f,expr) in enumerate([('A','1/2+3/4=5/4'),('A','1/(2+3)=1/5'),('B','1/2+3/4=5/4'),('B','1/(2+3)=1/5')]):
        expr_card(out,f,expr,52+i*318,167,301,675,21,expr.replace('/',' ÷ ').replace('+',' + ').replace('=',' = '))
    return ''.join(out)+'</svg>'

def nested():
    w,h=1370,920
    out=head(w,h,'Nested scope on fixed lateral lanes','Outer scope occupies the left lane; its nested scope occupies the right. The two depth lanes stay within the 6U width envelope.')
    expr='2*(3+4*(5+1))=54'
    for i,f in enumerate(('A','B')):
        x=52+663*i
        expr_card(out,f,expr,x,167,635,715,22,'2 × (3 + 4 × (5 + 1)) = 54')
        # Explain which rails refer to which blocks, without adding marks to glyphs.
        out += [t(x+411,285,'Outer scope',15,700,ACCENT),t(x+411,308,'3 + 4 × (5 + 1)',14,400,MUTED),
                t(x+411,451,'Nested scope',15,700,ACCENT),t(x+411,474,'5 + 1',14,400,MUTED)]
    return ''.join(out)+'</svg>'

if __name__=='__main__':
    test()
    for filename,content in [('scope-precedence.svg',precedence()),('scope-fractions.svg',fraction_study()),('scope-nested.svg',nested())]:
        ET.fromstring(content);(OUT/filename).write_text(content+'\n',encoding='utf-8');print('Wrote',filename)
