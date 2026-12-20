"""Original enclosed numerical studies. All artwork generated as simple vector geometry.
Exploratory prototypes, not finalized numeric mappings or a live renderer change."""
from pathlib import Path
from math import sin, cos, radians
from xml.etree import ElementTree as ET
from generate_design import svg_begin, rect, t, line
from generate_multistate import digits_for, states_for, MAX

OUT=Path(__file__).resolve().parent
STROKE=.13
W=3.40
R=W/2
FAMILIES={
    'A': ('Circuit panel',2.45,'Central spine, stepped data traces'),
    'B': ('Orbital capsule',2.60,'Concentric arcs in angular sectors'),
    'C': ('Perimeter register',2.05,'Paired inward ticks on frame edges'),
    'D': ('Dual-rail circuit',2.35,'Gaps, bridges, nodes and bypasses'),
}
PORTS=((-1,-1),(1,-1),(-1,1),(1,1))
ANGLES=(-135,-45,135,45)
INK='#d5f8db'; MUTED='#91ae9b'; ACCENT='#72cd91'; BG='#0b1513'; CARD='#10231d'; BORDER='#2e473d'

def path(d): return f'<path d="{d}"/>'
def circle(x,y,r): return f'<circle cx="{x:.6f}" cy="{y:.6f}" r="{r:.6f}"/>'
def seg(x,y,a,b): return path(f'M{x:.6f} {y:.6f} L{a:.6f} {b:.6f}')
def sq(x,y,r): return path(f'M{x-r:.6f} {y-r:.6f} H{x+r:.6f} V{y+r:.6f} H{x-r:.6f} Z')
def arc(x,y,r,angle):
    s,e=radians(angle-30),radians(angle+30)
    return path(f'M{x+r*cos(s):.6f} {y+r*sin(s):.6f} A{r} {r} 0 0 1 {x+r*cos(e):.6f} {y+r*sin(e):.6f}')

def bounds(family,value):
    n=len(digits_for(value,256))
    h=W+(n-1)*FAMILIES[family][1]
    return h+STROKE

def frame(family,h):
    if family=='B':
        # A circular outline for one place; a capsule for multiple places.
        # The small inward upper notch keys orientation.
        return [path(f'M{-R} {R} A{R} {R} 0 0 1 {R} {R} V{h-R} A{R} {R} 0 0 1 {-R} {h-R} Z'),
                seg(0,0,0,.28)]
    # Chamfered upper-left corner only, for orientation (common square/rectangle class marker).
    return [path(f'M{-R} .3 L{-R+.3} 0 H{R} V{h} H{-R} Z')]

def port(family,cy,slot,state):
    side,level=PORTS[slot]; y=cy+.60*level
    if family=='A':
        x=side
        if state==0:return []
        if state==1:return [path(f'M0 {y:.6f} H{.70*x} V{y+.20*level:.6f}')]
        if state==2:return [path(f'M0 {y:.6f} H{.75*x} V{y+.20*level:.6f} H{1.02*x}'),
                            circle(1.22*x,y+.20*level,.20)]
        return [seg(0,y,.78*x,y),path(f'M{.78*x} {y-.20:.6f} V{y+.20:.6f}'),seg(.78*x,y-.20,1.22*x,y-.20),seg(.78*x,y+.20,1.22*x,y+.20)]
    if family=='B':
        out=[]
        if state&1:out.append(arc(0,cy,.69,ANGLES[slot]))
        if state&2:out.append(arc(0,cy,1.15,ANGLES[slot]))
        return out
    if family=='C':
        # Paired marks on the invariant side wall. The upper pair bit is worth 1,
        # lower pair bit is worth 2, within the associated quaternary port.
        return [seg(side*R,y+offset,side*(R-.54),y+offset)
                for bit,offset in [(1,-.20),(2,.20)] if state&bit]
    if family=='D':
        x=side*.75; a=y-.36; b=y+.36
        if state==0:return []
        if state==1:return [seg(x,a,x,b)]
        if state==2:return [seg(x,a,x,y-.22),circle(x,y,.22),seg(x,y+.22,x,b)]
        return [path(f'M{x} {a:.6f} H{x+side*.38} V{b:.6f} H{x}')]
    raise ValueError('unknown family')

def cell_parts(family,cy,digit):
    # A cell always has an invariant indexing datum, even with all-zero payload.
    if family=='A':base=[sq(0,cy,.14)]
    elif family=='B':base=[path(f'M0 {cy-.12:.6f} L.12 {cy:.6f} L0 {cy+.12:.6f} L-.12 {cy:.6f} Z')]
    else:base=[seg(-.17,cy,.17,cy)]
    data=[]
    for i,state in enumerate(states_for(digit,256)):
        data.extend(port(family,cy,i,state))
    return base+data

def glyph(family,value):
    digits=digits_for(value,256)
    pitch=FAMILIES[family][1]; centers=[R+i*pitch for i in range(len(digits))]
    h=W+(len(digits)-1)*pitch
    out=[f'<g fill="none" stroke="currentColor" stroke-width="{STROKE}" stroke-linejoin="round" stroke-linecap="round">']
    out+=frame(family,h)
    if family=='A':
        # Shared axial spine is interrupted at invariant square roots.
        previous=.40
        for cy in centers:
            out.append(seg(0,previous,0,cy-.14)); previous=cy+.14
        out.append(seg(0,previous,0,h-.40))
    if family=='D':
        # Two rails interrupted at four stations per cell; state determines topology.
        for side in (-1,1):
            x=.75*side; previous=.40
            for cy in centers:
                for y in (cy-.60,cy+.60):
                    out.append(seg(x,previous,x,y-.36)); previous=y+.36
            out.append(seg(x,previous,x,h-.40))
    for cy,digit in zip(centers,digits):
        out.extend(cell_parts(family,cy,digit))
    return ''.join(out)+'</g>'

def block(family,value,x,y,u,ink=INK):
    return f'<g transform="translate({x} {y}) scale({u})" color="{ink}">{glyph(family,value)}</g>'

def verify():
    # Geometric signature uniqueness is checked across all 256 single-cell values.
    # Independent port signatures serve as a reversible lookup for generated primitives.
    decoded=0
    for family in FAMILIES:
        table={}
        for digit in range(256):
            signature=tuple(sorted(cell_parts(family,R,digit)))
            if signature in table:
                raise AssertionError(f'Duplicate signature {family}/{digit}')
            table[signature]=digit
        for value in list(range(256))+[256,257,65535,65536,2**32-1,2**32,MAX]:
            pitch=FAMILIES[family][1]
            observed=[]
            for i,digit in enumerate(digits_for(value,256)):
                # Translate each cell to the nominal origin before the lookup.
                cy=R+i*pitch
                pts=cell_parts(family,cy,digit)
                # Verify each rendered state topology has one unique match in its own station.
                states=[]
                for slot in range(4):
                    payload=port(family,cy,slot,states_for(digit,256)[slot])
                    options=[s for s in range(4) if port(family,cy,slot,s)==payload]
                    assert len(options)==1
                    states.append(options[0])
                inferred=sum(s*4**(3-i) for i,s in enumerate(states))
                assert pts==cell_parts(family,cy,inferred)
                assert table[tuple(sorted(cell_parts(family,R,inferred)))]==inferred
                observed.append(inferred)
            out=0
            for d in observed:out=out*256+d
            assert out==value
            ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg">'+glyph(family,value)+'</svg>')
            decoded+=1
    print(f'{decoded} generated-value checks; 1024 distinct single-cell signatures across four families; SVG XML parsed')

def head(w,h,title,subtitle):
    return [svg_begin(w,h,title,subtitle),rect(0,0,w,h,BG),t(52,51,'NECROTEK / NAMNS • ENCLOSED STUDIES',17,700,ACCENT),
            t(52,99,title,42,700,INK),t(54,134,subtitle,17,400,MUTED)]

def comparison():
    w,h=1530,1210
    out=head(w,h,'Four enclosed numeral architectures','Equivalent values at the same unit scale. The enclosure identifies magnitude fields; internal geometry carries data.')
    values=[0,20,173,255,256,65535]
    xs=[385,585,785,985,1185,1385]
    for x,v in zip(xs,values):out.append(t(x,175,f'{v:,}',22,700,INK,'middle'))
    for row,(f,(title,pitch,desc)) in enumerate(FAMILIES.items()):
        y=190+row*240
        out += [rect(52,y,1426,220,CARD,BORDER,14),
                t(73,y+36,f'{f} / {title}',22,700,INK),
                t(73,y+64,desc,13,400,MUTED),
                t(73,y+98,f'Pitch {pitch:.2f}U',15,400,ACCENT)]
        for x,v in zip(xs,values):
            out += [block(f,v,x,y+12,28),
                    t(x,y+204,f'{len(digits_for(v,256))} cell'+('s' if v>255 else ''),14,400,MUTED,'middle')]
    out += [t(52,1176,'Uniform outer width 3.40U (centerline), stroke 0.13U. All four are base-256 studies; no approved numeric artwork.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def anatomy():
    w,h=1200,900
    out=head(w,h,'Four ways to encode a state','All designs retain the same four base-4 positional weights: upper-left 64, upper-right 16, lower-left 4, lower-right 1.')
    names={'A':['Absent','Elbow','Ring','Split trace'],'B':['Absent','Inner arc','Outer arc','Both arcs'],
           'C':['Absent','Upper tick','Lower tick','Both ticks'],'D':['Gap','Bridge','Ring','Bypass']}
    for i,(f,(title,pitch,desc)) in enumerate(FAMILIES.items()):
        y=163+i*172
        out += [rect(52,y,1096,155,CARD,BORDER,12),t(72,y+33,f'{f} / {title}',21,700,INK),
                t(72,y+60,desc,13,400,MUTED)]
        # Isolate the upper right port, whose positional weight is 16.
        for state,x in enumerate([430,625,820,1015]):
            out += [block(f,state*16,x,y+11,32),t(x,y+139,f'{state}  /  {names[f][state]}',14,700,ACCENT,'middle')]
    out += [t(52,872,'One port changes while the three other ports remain in state 0. Every glyph retains its frame and datum.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

if __name__=='__main__':
    verify()
    for filename,content in [('enclosed-numeral-comparison.svg',comparison()),('enclosed-numeral-states.svg',anatomy())]:
        ET.fromstring(content)
        (OUT/filename).write_text(content+'\n',encoding='utf-8')
        print('Wrote',filename)
