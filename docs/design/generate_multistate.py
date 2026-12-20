"""Original NAMNS radix studies. Run from any directory; standard library only."""
from pathlib import Path
from math import hypot
from xml.etree import ElementTree as ET
from generate_design import Glyph, validate, svg_begin, block, rect, t, line

OUT = Path(__file__).resolve().parent
STROKE = .13
RADICES = (16,64,256)
PORTS = {
    16: ((-1,0),(1,0)),
    64: ((-1,-1),(1,-1),(1,1)),
    256: ((-1,-1),(1,-1),(-1,1),(1,1)),
}
PITCH = {16:1.45,64:2.05,256:2.05}
LANE = 1.35
ROOT_R = .5
RING_R = .275
FIRST = 1.85
FOOT_GAP = 1.05
HEADER_TICKS = {16:1,64:2,256:3}
MAX = (1<<64)-1
INK='#d5f8db'; MUTED='#91ae9b'; ACCENT='#72cd91'; BG='#0b1513'; CARD='#10231d'; BORDER='#2e473d'

def digits_for(value, radix):
    if radix not in RADICES or type(value) is not int or not 0<=value<=MAX:
        raise ValueError('Invalid radix or unsigned 64-bit magnitude')
    digits = []
    while value:
        value, digit = divmod(value, radix)
        digits.append(digit)
    return list(reversed(digits)) or [0]

def states_for(digit, radix):
    return [(digit // (4**i))%4 for i in reversed(range(len(PORTS[radix])))]

def draw_port(g, name, cy, port, state):
    """Invariant root attachment and terminal side lane for each port.
    All y offsets are defined relative to a root row."""
    side, level = port
    ax = side*(.5 if not level else .4)
    ay = cy + .30*level
    bx = side*.92
    by = cy + .55*level
    tx = side*LANE
    if state == 0:
        return
    if state == 1:
        g.line(ax,ay,bx,by)
    elif state == 2:
        g.node(name,tx,by,RING_R)
        dx,dy = tx-ax,by-ay
        length = hypot(dx,dy)
        g.line(ax,ay,tx-RING_R*dx/length,by-RING_R*dy/length)
    elif state == 3:
        g.line(ax,ay,bx,by)
        g.line(bx,by,tx,by-.22)
        g.line(bx,by,tx,by+.22)
    else:
        raise ValueError('Unsupported port state')

def cell(g, name, cy, digit, radix):
    g.node(name,0,cy,ROOT_R)
    for i,(port,state) in enumerate(zip(PORTS[radix], states_for(digit,radix))):
        draw_port(g,f'{name}_p{i}',cy,port,state)
    return g

def numeral(value, radix):
    digits=digits_for(value,radix)
    foot=FIRST+(len(digits)-1)*PITCH[radix]+FOOT_GAP
    g=Glyph(foot)
    g.node('head',0,0)
    g.line(-.72,-.42,0,0).line(.72,-.42,0,0)
    for k in range(HEADER_TICKS[radix]):
        y=.25+k*.37
        g.line(0,y,-.35,y)
    prev='head'
    for i,digit in enumerate(digits):
        name=f'root{i}'
        cell(g,name,FIRST+i*PITCH[radix],digit,radix)
        g.edge(prev,name)
        prev=name
    g.node('foot',0,foot)
    g.edge(prev,'foot')
    g.line(-.50,foot,.50,foot)
    return g

def decode_geometry(g):
    """Decode generated geometric primitives, not names or stored digit values.
    Not an OCR decoder or complete malformed-shape validator."""
    circles=[p[1:] for p in g.geometry() if p[0]=='circle']
    lines=[p[1:] for p in g.geometry() if p[0]=='line']
    roots=sorted(y for x,y,r in circles if abs(x)<1e-8 and abs(r-ROOT_R)<1e-8)
    tags=sum(abs(a)<1e-8 and abs(c+.35)<1e-8 and abs(b-d)<1e-8 and
             any(abs(b-(.25+k*.37))<1e-8 for k in range(3)) for a,b,c,d in lines)
    if tags not in (1,2,3): raise ValueError('Radix tag missing or invalid')
    radix=RADICES[tags-1]; pitch=PITCH[radix]
    if not roots or any(abs(y-(FIRST+i*pitch))>1e-8 for i,y in enumerate(roots)):
        raise ValueError('Invalid root spacing')
    digits=[]
    for cy in roots:
        digit=0
        for side,level in PORTS[radix]:
            def in_port(x,y):
                return (side*x > .39 and abs(y-cy)<pitch/2 and
                        (level==0 or level*(y-cy)>0))
            n_lines=sum(in_port(a,b) and in_port(c,d) for a,b,c,d in lines)
            n_rings=sum(in_port(x,y) for x,y,r in circles if abs(r-RING_R)<1e-8)
            state={(0,0):0,(1,0):1,(1,1):2,(3,0):3}.get((n_lines,n_rings))
            if state is None: raise ValueError('Unknown port topology')
            digit=4*digit+state
        digits.append(digit)
    value=0
    for digit in digits: value=value*radix+digit
    if digits!=digits_for(value,radix):
        raise ValueError('Noncanonical magnitude')
    return radix,value

def check():
    tests=0
    for radix in RADICES:
        values=list(range(radix)) + [radix,radix+1,radix**2-1,radix**2,65535,65536,2**32-1,2**32,MAX]
        for value in values:
            g=numeral(value,radix)
            validate(g,f'{radix}/{value}', STROKE)
            assert decode_geometry(g)==(radix,value)
            # All ring endpoints must remain in their declared fixed side lane.
            assert all(abs(abs(x)-LANE)<1e-8 for x,y,r in g.nodes.values() if r==RING_R)
            tests+=1
    for bad in [-1,MAX+1,1.1,True]:
        try: digits_for(bad,64)
        except ValueError: pass
        else: raise AssertionError('Invalid magnitude accepted')
    print(f'{tests} geometry round trips; all 336 single-cell states, selected multi-cell boundaries, invalid inputs')

def heading(w,h,title,subtitle):
    return [svg_begin(w,h,title,subtitle),rect(0,0,w,h,BG),
            t(55,52,'NECROTEK / NAMNS-0.1',17,700,ACCENT),
            t(55,100,title,43,700,INK),t(56,134,subtitle,17,400,MUTED)]

def anatomy():
    w,h=1260,940
    out=heading(w,h,'Multistate numeral grammar','Four reusable modifier states; two, three or four ports per primary axial node.')
    out += [rect(55,166,1150,255,CARD,BORDER,14),t(77,200,'Four structural states',22,700,INK)]
    labels=['Absent','Notch','Ring','Bifurcation']
    for s in range(4):
        cx=210+s*290;cy=306;u=55
        g=Glyph();g.node('root',0,0,ROOT_R)
        g.line(0,-.95,0,-ROOT_R).line(0,ROOT_R,0,.95)
        draw_port(g,'p',0,(1,0),s)
        out += [block(g,cx-20,cy,u,INK),t(cx,391,f'{s}  /  {labels[s]}',18,700,ACCENT,'middle')]
    out += [t(55,466,'Port positions and weights',24,700,INK),
            t(55,492,'Highest place weight first; fixed lateral lanes and a separate radix tag on the complete frame.',16,400,MUTED)]
    for i,radix in enumerate(RADICES):
        x=55+i*389; y=515; cw=372; cx=x+cw/2; cy=y+151;u=58
        out += [rect(x,y,cw,344,CARD,BORDER,14),
                t(x+20,y+35,f'Base {radix}',24,700,INK),
                t(x+20,y+61,f'{len(PORTS[radix])} ports  /  {2*len(PORTS[radix])} bits per cell',15,400,MUTED)]
        g=Glyph().node('root',0,0,ROOT_R)
        g.line(0,-1.10,0,-ROOT_R).line(0,ROOT_R,0,1.10)
        for k,port in enumerate(PORTS[radix]):
            draw_port(g,f'p{k}',0,port,2)
        out += [line(cx-LANE*u,cy-75,cx-LANE*u,cy+75,'#39624b',1,'5 5'),
                line(cx+LANE*u,cy-75,cx+LANE*u,cy+75,'#39624b',1,'5 5'),block(g,cx,cy,u,INK)]
        for k,(side,level) in enumerate(PORTS[radix]):
            weight=4**(len(PORTS[radix])-1-k)
            px=cx+side*(LANE*u+38);py=cy+level*.55*u
            out += [t(px,py+5,str(weight),17,700,ACCENT,'middle')]
        out += [t(cx,y+258,'Digit = sum of port state × weight',15,400,MUTED,'middle'),
                t(cx,y+284,f'0–{radix-1} per cell',19,700,INK,'middle'),
                t(cx,y+314,f'Root pitch {PITCH[radix]:.2f}U',15,400,MUTED,'middle')]
    out += [t(55,905,'Dashed guides and weight labels are annotations. An absent modifier denotes zero; the axial root is always present.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def compare():
    w,h=1420,1190
    out=heading(w,h,'Equal-value numeral comparison','Same magnitude, different positional radix. Each row uses the same drawing scale.')
    vals=[0,20,173,255,256,65535]
    xs=[290,485,680,875,1070,1265]
    for cx,v in zip(xs,vals):
        out += [t(cx,173,f'{v:,}',21,700,INK,'middle')]
    for idx,radix in enumerate(RADICES):
        y=190+idx*298
        out += [rect(55,y,1310,280,CARD,BORDER,14),
                t(77,y+39,f'Base {radix}',26,700,INK),
                t(77,y+66,f'{2*len(PORTS[radix])} bits/cell',16,400,MUTED),
                t(77,y+92,f'{HEADER_TICKS[radix]} header tag(s)',14,400,MUTED)]
        for cx,v in zip(xs,vals):
            g=numeral(v,radix)
            out += [block(g,cx,y+27,29,INK),
                    t(cx,y+262,f'{len(digits_for(v,radix))} cell(s)',15,400,ACCENT,'middle')]
    out += [t(55,1127,'Each magnitude has one uninterrupted frame; roots represent radix places. The top tag identifies the radix.',17,400,MUTED),
            t(55,1156,'U = primary node diameter • stroke 0.13U • no color-dependent information • leading zero places omitted',15,400,MUTED)]
    return ''.join(out)+'</svg>'

if __name__=='__main__':
    check()
    for filename,svg in [('multistate-anatomy.svg',anatomy()),('multistate-comparison.svg',compare())]:
        ET.fromstring(svg)
        (OUT/filename).write_text(svg+'\n',encoding='utf-8')
        print('Wrote',filename)
