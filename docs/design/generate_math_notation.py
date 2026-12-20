"""Original NAMNS mathematical notation studies, candidate A2/B2.
Preserves older profiles. Visual grammar and exact arithmetic examples; no expression OCR/parser."""
from pathlib import Path
from math import sin,cos,radians,sqrt
from fractions import Fraction
from xml.etree import ElementTree as ET
from generate_design import svg_begin,rect,t,line
from generate_enclosed import (path,seg,circle,cell_parts,frame,FAMILIES,W,R,STROKE,INK,MUTED,ACCENT,BG,CARD,BORDER)
from generate_multistate import digits_for,states_for,MAX

OUT=Path(__file__).resolve().parent
CR=2.15
PAD=1.15
GAP=.65
# Left = operation family; right = direct/inverse/third relation.
OPS={
 'add':(1,1),'subtract':(1,2),'multiply':(2,1),'divide':(2,2),
 'power':(3,1),'root':(3,2),'equal':(0,1),'less':(0,2),'greater':(0,3),
 'negate':(1,3), # unary expression (literal sign is separate)
}
UNITS={'m':(1,1),'s':(1,2),'kg':(1,3),'A':(2,1),'K':(2,2),'mol':(3,1),'cd':(3,2)}
NAMES={'add':'+  Add','subtract':'−  Subtract','multiply':'×  Multiply','divide':'÷  Divide',
       'power':'Power','root':'Root','equal':'=  Equal','less':'<  Less','greater':'>  Greater','negate':'Negate expression'}
SYMBOLS={'add':'+','subtract':'−','multiply':'×','divide':'÷','power':'^','root':'root','equal':'=','less':'<','greater':'>'}

def group_start():
    return f'<g fill="none" stroke="currentColor" stroke-width="{STROKE}" stroke-linecap="round" stroke-linejoin="round">'

def magnitude_height(family,value):
    return W+(len(digits_for(abs(value),256))-1)*FAMILIES[family][1]

def numeric(family,value):
    if family not in ('A','B') or type(value) is not int or abs(value)>MAX:
        raise ValueError('Expected supported family and signed magnitude')
    digits=digits_for(abs(value),256)
    pitch=FAMILIES[family][1]; centers=[R+i*pitch for i in range(len(digits))]
    h=magnitude_height(family,value)
    out=[group_start()]
    if family=='A':
        # Equal diagonal chamfers retain symmetry; top index key breaks rotation ambiguity.
        out += [path(f'M{-R} .3 L{-R+.3} 0 H{R} V{h-.3} L{R-.3} {h} H{-R} Z'),
                seg(0,0,0,.24)]
        previous=.53
        for cy in centers:
            out.append(seg(0,previous,0,cy-.14));previous=cy+.14
        out.append(seg(0,previous,0,h-.53))
    else:out+=frame(family,h)
    for cy,digit in zip(centers,digits):out.extend(cell_parts(family,cy,digit))
    # Literal negative sign: two inward bottom ticks, separate from top orientation key and cradle.
    if value<0:
        for x in (-.28,.28):
            y=h if family=='A' else h-R+sqrt(R*R-x*x)
            out.append(seg(x,y,x,y-.24))
    return ''.join(out)+'</g>'

def marker(x,y,nx,ny,state):
    """Topology shared across both operator styles; outward normal n."""
    if state==0:return []
    tx,ty=-ny,nx
    p=lambda a,b=0:(x+a*nx+b*tx,y+a*ny+b*ty)
    if state==1:return [seg(x,y,*p(.32))]
    if state==2:return [seg(x,y,*p(.27)),circle(*p(.43),.16)]
    if state==3:
        a,b=p(.21)
        return [seg(x,y,a,b),seg(a,b,*p(.48,-.15)),seg(a,b,*p(.48,.15))]
    raise ValueError('Bad marker state')

def top_cradle(family,code):
    if len(code)!=2 or any(type(q)is not int or not 0<=q<=3 for q in code):raise ValueError('Bad cradle code')
    out=[group_start()]
    if family=='B':
        a=CR*cos(radians(8)); b=R-CR*sin(radians(8))
        out.append(path(f'M{-a:.6f} {b:.6f} A{CR} {CR} 0 0 1 {a:.6f} {b:.6f}'))
        for angle,state in zip((-135,-45),code):
            nx,ny=cos(radians(angle)),sin(radians(angle))
            out.extend(marker(CR*nx,R+CR*ny,nx,ny,state))
    elif family=='A':
        out.append(path(f'M{-CR} {R-.30} V-.02 L-1.72 -.45 H1.72 L{CR} -.02 V{R-.30}'))
        for x,state in zip((-.90,.90),code):out.extend(marker(x,-.45,0,-1,state))
    else:raise ValueError('Bad style')
    return ''.join(out)+'</g>'

def check_residue(value):
    """Two-bit check: sum of quaternary states modulo four."""
    return sum(s for digit in digits_for(abs(value),256) for s in states_for(digit,256))%4

def post_code(value,post):
    if post=='check':return (0,check_residue(value))
    if post in UNITS:return UNITS[post]
    raise ValueError('Unknown postfix')

def term(family,value,incoming=None,post=None):
    if incoming is not None and incoming not in OPS:raise ValueError('Unknown operator')
    h=magnitude_height(family,value)
    offset=PAD if incoming else 0
    total=offset+h+(PAD if post else 0)
    out=[f'<g transform="translate(0 {offset})">',numeric(family,value)]
    if incoming:out.append(top_cradle(family,OPS[incoming]))
    if post:out.append(f'<g transform="translate(0 {h}) scale(1 -1)">{top_cradle(family,post_code(value,post))}</g>')
    return ''.join(out)+'</g>',total

def term_block(family,value,x,y,u,incoming=None,post=None):
    content,h=term(family,value,incoming,post)
    return f'<g color="{INK}" transform="translate({x} {y}) scale({u})">{content}</g>',h*u

def chain(family,entries):
    out=[];y=0
    for value,op in entries:
        s,h=term(family,value,op)
        out.append(f'<g transform="translate(0 {y})">{s}</g>')
        y+=h+GAP
    return ''.join(out),y-GAP

def scope(h,divider=None):
    # Scope rails are deliberately separate from magnitude frame and cradle.
    x=2.68; top=-.24;bottom=h+.24;lip=.27
    out=[group_start(),path(f'M{-x+lip} {top} H{-x} V{bottom} H{-x+lip} M{x-lip} {top} H{x} V{bottom} H{x-lip}')]
    if divider is not None:out.append(seg(-1.54,divider,1.54,divider))
    return ''.join(out)+'</g>'

def fraction(family,num,den):
    if type(num)is not int or type(den)is not int or den<=0:
        raise ValueError('Denominator must be a positive integer')
    a,ha=term(family,num);b,hb=term(family,den);gap=1.40
    total=ha+gap+hb
    return a+f'<g transform="translate(0 {ha+gap})">{b}</g>'+scope(total,ha+gap/2),total

def placed(content,x,y,u):
    return f'<g color="{INK}" transform="translate({x} {y}) scale({u})">{content}</g>'

def verify():
    assert len(set(OPS.values()))==len(OPS)
    assert not set(UNITS.values())&{(0,i) for i in range(4)}
    for f in ('A','B'):
        forms={top_cradle(f,(a,b)) for a in range(4) for b in range(4)}
        assert len(forms)==16
        for v in (-MAX,-256,-1,0,20,173,255,256,MAX):
            for op in (None,*OPS):
                s,h=term(f,v,op)
                ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{s}</svg>')
            for post in ('check',*UNITS):
                s,h=term(f,v,'add',post);ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{s}</svg>')
        for n,d in ((3,8),(-7,5),(256,257)):
            s,h=fraction(f,n,d);ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{s}</svg>')
        assert numeric(f,5)!=numeric(f,-5)
        assert abs(CR)+STROKE/2<3
        assert 2.68+STROKE/2<3
    # All single-quaternary-state mutations change the modulo-four checksum.
    tested=0
    for v in range(256):
        states=states_for(v,256);old=check_residue(v)
        for i in range(4):
            for q in range(4):
                if q!=states[i]:
                    m=states.copy();m[i]=q
                    w=sum(s*4**(3-j) for j,s in enumerate(m))
                    assert check_residue(w)!=old
                    tested+=1
    assert 20+5==25 and 2**8==256 and 81**.5==9
    assert Fraction(3,8)+Fraction(5,8)==1 and (2+3)*4==20
    assert 3*256**12==237684487542793012780631851008
    print(f'16 cradle combinations per family, signed/annotated SVG cases parsed; {tested} single-port check mutations detected')

def head(w,h,title,sub):
    return [svg_begin(w,h,title,sub),rect(0,0,w,h,BG),
            t(52,52,'NECROTEK / NAMNS • MATHEMATICAL STUDIES',17,700,ACCENT),
            t(52,100,title,42,700,INK),t(54,134,sub,17,400,MUTED)]

def atlas():
    w,h=1670,790
    out=head(w,h,'Incoming mathematical operators','A detached outer cradle belongs to the following operand; the operand frame and payload remain unchanged.')
    ops=list(OPS)[:9];xs=[142+173*i for i in range(9)]
    for op,x in zip(ops,xs):out.append(t(x,175,NAMES[op],15,700,INK,'middle'))
    for i,f in enumerate(('A','B')):
        y=193+i*266
        out += [rect(52,y,1566,243,CARD,BORDER,14),t(70,y+30,'A2 / Circuit' if f=='A' else 'B2 / Orbital',18,700,ACCENT)]
        for op,x in zip(ops,xs):
            s,h=term_block(f,173,x,y+52,33,op)
            out.append(s)
            a,b=OPS[op];out.append(t(x,y+228,f'({a}, {b})',13,400,MUTED,'middle'))
    out += [t(52,753,'Left marker = family (0 relation, 1 additive, 2 multiplicative, 3 power/root). Right marker = member of family. No color dependence.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def equations():
    w,h=1360,876
    out=head(w,h,'Whole mathematical expressions','Read top to bottom. Operators are carried by the next operand, not drawn inside the numerical field.')
    series=[('A','20 + 5 = 25',[(20,None),(5,'add'),(25,'equal')]),('B','20 + 5 = 25',[(20,None),(5,'add'),(25,'equal')]),
            ('A','2^8 = 256',[(2,None),(8,'power'),(256,'equal')]),('B','2^8 = 256',[(2,None),(8,'power'),(256,'equal')])]
    for i,(f,label,entries) in enumerate(series):
        x=52+i*318; y=167;cx=x+136;gy=y+88;u=33
        out += [rect(x,y,302,671,CARD,BORDER,14),t(x+20,y+34,label,22,700,INK),
                t(x+20,y+60,'A2 / Circuit' if f=='A' else 'B2 / Orbital',15,400,MUTED)]
        content,ht=chain(f,entries);out.append(placed(content,cx,gy,u))
        offset=0
        for value,op in entries:
            _,th=term(f,value,op)
            cy=gy+(offset+(PAD if op else 0)+R)*u
            label=(SYMBOLS[op]+' ' if op else '')+str(value)
            out.append(t(cx+91,cy+5,label,15,400,ACCENT))
            offset+=th+GAP
    return ''.join(out)+'</svg>'

def extensions():
    w,h=1510,1065
    out=head(w,h,'Scope, sign and metadata extensions','Independent channels prevent a sign, a unit or a validation marker from changing the magnitude or arithmetic operator.')
    # First row: single-term annotations, matched visual profiles.
    cards=[('Signed magnitude','−173: paired inward footer ticks',-173,None),('Measurement','+42 m: incoming + and outgoing unit',42,'m'),
           ('Validation','42: lower cradle, residue 2',42,'check')]
    for j,(label,sub,value,post) in enumerate(cards):
        x=52+j*474;y=169
        out += [rect(x,y,456,342,CARD,BORDER,13),t(x+20,y+34,label,23,700,INK),t(x+20,y+61,sub,15,400,MUTED)]
        for i,f in enumerate(('A','B')):
            cx=x+121+i*210;gy=y+91
            s,h=term_block(f,value,cx,gy,36,'add' if post=='m' else None,post)
            out += [s,t(cx,y+320,'A2' if f=='A' else 'B2',15,700,ACCENT,'middle')]
    # Exact fraction and grouped expression at the same scale within each example.
    x=52;y=531
    out += [rect(x,y,456,495,CARD,BORDER,13),t(x+20,y+35,'Exact fraction',23,700,INK),
            t(x+20,y+61,'3 / 8: two fields, divider and scope rails',15,400,MUTED)]
    for i,f in enumerate(('A','B')):
        s,h=fraction(f,3,8);cx=x+121+i*210
        out += [placed(s,cx,y+96,36),t(cx,y+471,'A2' if f=='A' else 'B2',15,700,ACCENT,'middle')]
    x=526
    out += [rect(x,y,456,495,CARD,BORDER,13),t(x+20,y+35,'Explicit grouping',23,700,INK),
            t(x+20,y+61,'(2 + 3) × 4 = 20',15,400,MUTED)]
    first,h=chain('A',[(2,None),(3,'add')]);rest,rh=chain('A',[(4,'multiply'),(20,'equal')])
    allparts=first+scope(h)+f'<g transform="translate(0 {h+GAP+.24})">{rest}</g>'
    out += [placed(allparts,x+228,y+89,19),t(x+316,y+141,'Scope',15,700,ACCENT),line(x+286,y+137,x+310,y+137,ACCENT,1)]
    x=1000
    out += [rect(x,y,456,495,CARD,BORDER,13),t(x+20,y+35,'Magnitude compression',23,700,INK),
            t(x+20,y+61,'3 × 256^12: compact exact notation',15,400,MUTED)]
    compact,h=chain('B',[(3,None),(256,'multiply'),(12,'power')])
    out += [placed(compact,x+202,y+89,22)]
    off=0
    for value,op in [(3,None),(256,'multiply'),(12,'power')]:
        _,th=term('B',value,op);cy=y+89+(off+(PAD if op else 0)+R)*22
        out.append(t(x+280,cy+5,(SYMBOLS[op]+' ' if op else '')+str(value),15,400,ACCENT));off+=th+GAP
    return ''.join(out)+'</svg>'

def wide16(family,value):
    """Two fixed byte columns in a one-row wide register; different typed layout."""
    if type(value) is not int or not 0<=value<65536:raise ValueError('16-bit tile only')
    width=5.80;half=width/2;h=3.40
    out=[group_start()]
    if family=='A':
        out.append(path(f'M{-half} .3 L{-half+.3} 0 H{half} V{h-.3} L{half-.3} {h} H{-half} Z'))
    elif family=='B':
        c=half-R
        out.append(path(f'M{-c} 0 H{c} A{R} {R} 0 0 1 {c} {h} H{-c} A{R} {R} 0 0 1 {-c} 0 Z'))
    else:raise ValueError('Unsupported family')
    # Two top keys explicitly distinguish the two-column profile from ordinary signed numerals.
    for x in (-.28,.28):out.append(seg(x,0,x,.24))
    k=.85
    for cx,digit in zip((-1.38,1.38),divmod(value,256)):
        out.append(f'<g transform="translate({cx} {R}) scale({k})" stroke-width="{STROKE/k}">')
        if family=='A':out.extend([seg(0,-1.17,0,-.14),seg(0,.14,0,1.17)])
        out.extend(cell_parts(family,0,digit));out.append('</g>')
    return ''.join(out)+'</g>'

def wide_study():
    w,h=1410,748
    out=head(w,h,'High-capacity register tiles','Two base-256 fields share one wider frame: a fixed 16-bit register, read left high byte then right low byte.')
    for i,f in enumerate(('A','B')):
        x=52+i*661;y=168;u=40
        out += [rect(x,y,644,520,CARD,BORDER,14),t(x+20,y+39,'A2 / Circuit' if f=='A' else 'B2 / Orbital',25,700,INK),
                t(x+20,y+68,'65,535 = 255 × 256 + 255',15,400,MUTED)]
        out += [t(x+155,y+101,'Axial',17,700,ACCENT,'middle'),
                t(x+456,y+101,'16-bit tile',17,700,ACCENT,'middle'),
                placed(numeric(f,65535),x+155,y+126,u),
                placed(wide16(f,65535),x+456,y+126,u),
                t(x+155,y+389,'3.53U wide',15,400,MUTED,'middle'),
                t(x+155,y+412,f'{magnitude_height(f,65535)+STROKE:.2f}U high',15,400,MUTED,'middle'),
                t(x+456,y+289,'5.93U wide',15,400,MUTED,'middle'),
                t(x+456,y+312,'3.53U high',15,400,MUTED,'middle'),
                t(x+20,y+480,'Dual top keys select the two-column fixed-width layout.',15,400,MUTED)]
    out += [t(52,721,'The tile fits the 6U envelope but trades horizontal clearance for shorter axial length. Operators on wide tiles are not yet specified.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

if __name__=='__main__':
    verify()
    for f in ('A','B'):
        for v in (0,1,255,256,65535):
            ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg">'+wide16(f,v)+'</svg>')
    for filename,content in [('math-operator-atlas.svg',atlas()),('math-equations.svg',equations()),('math-extensions.svg',extensions()),('math-wide-register.svg',wide_study())]:
        ET.fromstring(content)
        (OUT/filename).write_text(content+'\n',encoding='utf-8')
        print('Wrote',filename)
