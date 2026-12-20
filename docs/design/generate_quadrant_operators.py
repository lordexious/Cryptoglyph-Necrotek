"""Original NAMNS A3/B3 connected quadrant operators.
Four occupancy segments and a fixed connecting spine; no operator-marker decorations.
A2/B2 numeric payloads and sign/orientation keys preserved."""
from pathlib import Path
from math import sin,cos,radians
from xml.etree import ElementTree as ET
from generate_design import svg_begin,rect,t,line
from generate_enclosed import path,seg,R,STROKE,INK,MUTED,ACCENT,BG,CARD,BORDER
from generate_math_notation import numeric,magnitude_height,group_start,CR

OUT=Path(__file__).resolve().parent
LIFT=CR-R
GAP=1.25 # clear centerline frame-to-frame separation, on one continuous math spine
END_ANGLE=8
# Mask display order is UL, UR, LL, LR (bits 8,4,2,1).
OPS={
 'add':(0,'+','Add'),
 'subtract':(8,'−','Subtract'),
 'multiply':(12,'×','Multiply'),
 'divide':(4,'÷','Divide'),
 'power':(2,'^','Power'),
 'root':(1,'root','Root'),
 'equal':(3,'=','Equal'),
 'less':(10,'<','Less'),
 'greater':(5,'>','Greater'),
}
BY_MASK={m:(key,sym,label) for key,(m,sym,label) in OPS.items()}
STYLE={'A':'A3 / Circuit','B':'B3 / Orbital'}

def quadrant(family,side,bottom,h):
    """Quarter starts at its axial apex. Side end is trimmed clear of the equator."""
    if side not in (-1,1):raise ValueError('side')
    if family=='A':
        d=f'M0 {-LIFT:.6f} H{side*1.72:.6f} L{side*CR:.6f} -.02 V{R-.30:.6f}'
    elif family=='B':
        a=CR*cos(radians(END_ANGLE));b=R-CR*sin(radians(END_ANGLE))
        d=f'M0 {-LIFT:.6f} A{CR} {CR} 0 0 {1 if side==1 else 0} {side*a:.6f} {b:.6f}'
    else:raise ValueError('family')
    return f'<g transform="translate(0 {h:.6f}) scale(1 -1)">{path(d)}</g>' if bottom else path(d)

def cradle(family,mask,h):
    if type(mask)is not int or not 0<=mask<16:raise ValueError('mask')
    return ''.join(quadrant(family,side,bottom,h) for bit,side,bottom in
                   [(8,-1,False),(4,1,False),(2,-1,True),(1,1,True)] if mask&bit)

def chain(family,entries):
    """entries = [(integer,None),(integer,'add'),...]; canonical operators belong
    to incoming operands. A zero mask is legal only with an incoming link."""
    if not entries or entries[0][1] is not None:raise ValueError('first operand must be unlinked')
    y=0;out=[];positions=[]
    for i,(value,op) in enumerate(entries):
        if i and op not in OPS:raise ValueError('linked term needs operation')
        mask=OPS[op][0] if i else 0
        h=magnitude_height(family,value);positions.append((y,h,value,op,mask))
        out.append(f'<g transform="translate(0 {y:.6f})">{numeric(family,value)}{group_start()}{cradle(family,mask,h)}')
        if i<len(entries)-1:
            # Physical link stops at each closed magnitude boundary, never enters payload.
            out.append(seg(0,h,0,h+GAP))
        elif mask&3:
            # On a terminal operand, a local tail joins any lower quadrant to its own frame.
            out.append(seg(0,h,0,h+LIFT))
        out.append('</g></g>')
        y+=h+GAP
    return ''.join(out),positions,positions[-1][0]+positions[-1][1]+(LIFT if positions[-1][4]&3 else 0)

def sample(family,value,mask):
    """Incoming-linked single operand sample, including structural tail as required."""
    h=magnitude_height(family,value)
    return numeric(family,value)+group_start()+seg(0,-.75,0,0)+cradle(family,mask,h)+(seg(0,h,0,h+LIFT) if mask&3 else '')+'</g>'

def placed(content,x,y,u):
    return f'<g transform="translate({x} {y}) scale({u})" color="{INK}">{content}</g>'

def verify():
    # Distinct canonical SVG primitive signatures for each four-bit occupancy.
    assert len(BY_MASK)==len(OPS)
    for f in ('A','B'):
        h=magnitude_height(f,42)
        patterns={cradle(f,m,h) for m in range(16)}
        assert len(patterns)==16
        # Exact mapping from each declared quadrant path to a bit.
        paths=[quadrant(f,s,b,h) for s,b in ((-1,False),(1,False),(-1,True),(1,True))]
        assert len(set(paths))==4
        for m in range(16):
            data=cradle(f,m,h)
            observed={ET.tostring(child) for child in ET.fromstring("<root>"+data+"</root>")}
            recovered=sum(1<<(3-i) for i,p in enumerate(paths) if ET.tostring(ET.fromstring(p)) in observed)
            assert recovered==m
            for n in (0,42,256,-5):
                ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg">'+sample(f,n,m)+'</svg>')
        # Every defined incoming operator is checked on one-cell and multi-cell operands.
        for op in OPS:
            for v in (0,42,256,-5):
                data,pos,height=chain(f,[(20,None),(v,op),(25,'equal')])
                assert pos[1][4]==OPS[op][0]
                ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg">'+data+'</svg>')
        for bad in ([(20,'add')],[(20,None),(5,None)]):
            try:chain(f,bad)
            except ValueError:pass
            else:raise AssertionError('Ambiguous chain accepted')
    # Intentional centerline connections; nonjoining cradle ends remain clear.
    assert GAP-2*LIFT-STROKE>=.12
    assert 2*CR*sin(radians(END_ANGLE))-STROKE>=.12
    assert .60-STROKE>=.12
    assert CR+STROKE/2<3
    assert 20+5==25 and 50-8==42 and 6*7==42 and 42//7==6 and 2**8==256 and 9**2==81 and 20<42
    print('32 distinct occupancy signatures, 128 rendered mask/value cases, 72 supported linked-operator chains, centerline clearances checked.')

def head(w,h,title,sub):
    return [svg_begin(w,h,title,sub),rect(0,0,w,h,BG),t(52,52,'NECROTEK / NAMNS • QUADRANT OPERATORS',17,700,ACCENT),
            t(52,100,title,42,700,INK),t(54,134,sub,17,400,MUTED)]

def operator_atlas():
    w,h=1670,790
    out=head(w,h,'The cradle is the operator','Only the quarter-segments change. A plain connected line denotes addition; all other positions remain geometrically invariant.')
    ops=list(OPS);xs=[142+173*i for i in range(9)]
    for op,x in zip(ops,xs):
        mask,sym,name=OPS[op]
        out.append(t(x,175,f'{sym}  {name}',15,700,INK,'middle'))
    for i,f in enumerate(('A','B')):
        y=193+i*266
        out += [rect(52,y,1566,243,CARD,BORDER,14),t(70,y+30,STYLE[f],18,700,ACCENT)]
        for op,x in zip(ops,xs):
            m=OPS[op][0];out += [placed(sample(f,173,m),x,y+61,34),t(x,y+228,f'{m:04b}',14,400,MUTED,'middle')]
    out += [t(52,753,'Mask order: upper-left • upper-right • lower-left • lower-right. The small inward frame key or data features are not operator marks.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def mask_atlas():
    w,h=1530,1190
    out=head(w,h,'Sixteen possible cradle topologies','All sixteen occupancy masks exist as geometric possibilities; seven are reserved, not assigned arithmetic meanings.')
    for fi,f in enumerate(('A','B')):
        for row in range(2):
            y=163+(fi*2+row)*245
            out += [rect(52,y,1426,226,CARD,BORDER,13),t(72,y+28,STYLE[f]+(' / masks 0–7' if row==0 else ' / masks 8–15'),17,700,ACCENT)]
            for i in range(8):
                m=row*8+i;cx=143+178*i
                out.append(placed(sample(f,42,m),cx,y+60,34))
                label=BY_MASK[m][2] if m in BY_MASK else 'Reserved'
                out.append(t(cx,y+206,f'{m:04b}  {label}',13,400,ACCENT if m in BY_MASK else MUTED,'middle'))
    out += [t(52,1163,'Every example is linked from above and carries the same payload, 42. No extra operator marks are introduced.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def equations():
    w,h=1510,1120
    out=head(w,h,'Connected arithmetic samples','Read downward along the central link. Each subsequent numeral carries an incoming operation, including a final result.')
    series=[
      ('20 + 5 = 25',[(20,None),(5,'add'),(25,'equal')]),
      ('50 − 8 = 42',[(50,None),(8,'subtract'),(42,'equal')]),
      ('6 × 7 = 42',[(6,None),(7,'multiply'),(42,'equal')]),
      ('42 ÷ 7 = 6',[(42,None),(7,'divide'),(6,'equal')]),
      ('2^8 = 256',[(2,None),(8,'power'),(256,'equal')])]
    for fi,f in enumerate(('A','B')):
        y=171+fi*461
        out += [t(52,y+25,STYLE[f],22,700,ACCENT)]
        for i,(label,entries) in enumerate(series):
            x=52+i*282;cx=x+115;gy=y+83;u=21
            out += [rect(x,y+39,270,411,CARD,BORDER,12),t(x+17,y+67,label,20,700,INK)]
            data,positions,h=chain(f,entries);out.append(placed(data,cx,gy,u))
            for top,nh,v,op,mask in positions:
                desc=(OPS[op][1]+' ' if op else '')+str(v)
                out.append(t(cx+69,gy+(top+R)*u+4,desc,14,400,ACCENT))
    return ''.join(out)+'</svg>'

def distinction():
    w,h=1100,620
    out=head(w,h,'The link determines arithmetic scope','Two adjacent numerals are independent unless connected on the reserved mathematical central axis.')
    for i,f in enumerate(('A','B')):
        x=52+i*507;y=166
        out += [rect(x,y,484,410,CARD,BORDER,14),t(x+18,y+32,STYLE[f],22,700,INK),
                t(x+125,y+64,'Independent',15,700,MUTED,'middle'),t(x+355,y+64,'20 + 5',15,700,ACCENT,'middle')]
        u=34;gy=y+83
        for v,dy in ((20,0),(5,3.4+GAP)):
            out.append(placed(numeric(f,v),x+125,gy+dy*u,u))
        data,pos,h=chain(f,[(20,None),(5,'add')]);out.append(placed(data,x+355,gy,u))
        out.append(t(x+242,y+383,'No cradle in either case; link = addition.',14,400,MUTED,'middle'))
    return ''.join(out)+'</svg>'

if __name__=='__main__':
    verify()
    for filename,content in [('quadrant-operator-atlas.svg',operator_atlas()),('quadrant-mask-atlas.svg',mask_atlas()),('quadrant-equations.svg',equations()),('quadrant-link-distinction.svg',distinction())]:
        ET.fromstring(content)
        (OUT/filename).write_text(content+'\n',encoding='utf-8')
        print('Wrote',filename)
