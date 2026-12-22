"""Original axial-semantic@0.1 study: dual-anchor predication, not a translation model.
Run from any directory with Python 3. Standard library only."""
from dataclasses import dataclass, replace
from itertools import product
from pathlib import Path
from xml.etree import ElementTree as ET
import re
from generate_design import Glyph, validate, svg_begin, rect, t, line, block

OUT = Path(__file__).resolve().parent
PITCH = 1.025
LANE = 1.35
STROKE = .13
SMALL = .275
CAP = .675
H = 4 * PITCH
BG, CARD, BORDER = '#0b1513', '#10231d', '#2e473d'
INK, MUTED, ACCENT = '#d5f8db', '#91ae9b', '#72cd91'
# Occupancy masks in left/right order, not universal or canonical meanings.
MOOD = {'command': 3, 'query': 2, 'assert': 1}
PRED = {'state': 0, 'set': 1, 'observe': 2, 'hold': 3}
ENTITY = {'entity': 0, 'construct': 1, 'system': 2, 'installation': 3}
STATE = {None: 0, 'active': 1, 'dormant': 2}
SIDES = ((1, -1), (2, 1))
PROFILE = 'axial-semantic@0.1-study1-r1'

@dataclass(frozen=True)
class Clause:
    mood: str
    predicate: str
    target: str
    property: str | None = None
    precondition: str | None = None
    authorization_asserted: bool = False
    immediate: bool = False

def check(c):
    if c.mood not in MOOD or c.predicate not in PRED or c.target not in ENTITY:
        raise ValueError('Unknown mood, predicate or entity category')
    if c.property not in STATE or c.precondition not in STATE:
        raise ValueError('Unknown operational state')
    if type(c.authorization_asserted) is not bool or type(c.immediate) is not bool:
        raise ValueError('Metadata flags are strict booleans')
    if c.predicate == 'state':
        if c.mood not in ('assert', 'query') or c.property is None or c.precondition is not None:
            raise ValueError('State predication requires assertion/query, one property and no prior condition')
    elif c.mood != 'command':
        raise ValueError('Set, hold and observe are commands in this study')
    elif c.predicate == 'observe':
        if c.property is not None:
            raise ValueError('Observe has no destination or maintained state')
    elif c.property is None:
        raise ValueError('Set and hold require a desired/maintained state')
    elif c.predicate == 'hold' and c.precondition is not None:
        raise ValueError('Hold does not accept a separate precondition in this study')
    if c.mood != 'command' and (c.authorization_asserted or c.immediate):
        raise ValueError('Command metadata appears only on commands')

def glyph(c):
    check(c)
    g = Glyph(H)
    g.node('head', 0, 0).node('predicate', 0, PITCH, .5)
    g.node('target', 0, 3*PITCH, .5).node('tail', 0, H)
    for a,b in (('head','predicate'), ('predicate','target'), ('target','tail')):
        g.edge(a,b)
    for bit,side in SIDES:
        x=side*LANE
        if MOOD[c.mood]&bit:
            g.line(0,0,side*CAP,0)
        if (c.authorization_asserted if side==-1 else c.immediate):
            g.node('context'+str(side),x,0,SMALL)
        if PRED[c.predicate]&bit:
            k='predicate'+str(side); g.node(k,x,PITCH,SMALL).edge('predicate',k)
        if STATE[c.property]&bit:
            k='property'+str(side); g.node(k,x,2*PITCH,SMALL)
            g.edge('predicate',k).edge(k,'target') # shared relational anchor
        if ENTITY[c.target]&bit:
            k='target'+str(side); g.node(k,x,3*PITCH,SMALL).edge('target',k)
        if STATE[c.precondition]&bit:
            k='condition'+str(side); g.node(k,x,H,SMALL).edge('target',k)
    return g

def signature(svg):
    """Decode from untransformed monochrome compound geometry, not an ID/label."""
    root = ET.fromstring(svg)
    if root.tag!='g' or root.attrib!={'fill':'none','stroke':'currentColor','stroke-width':'0.13','stroke-linecap':'round','stroke-linejoin':'round'}:
        raise ValueError('Not a canonical semantic geometry group')
    circles=set(); segments=set()
    for e in root:
        if list(e): raise ValueError('Unexpected nested element')
        if e.tag=='circle' and set(e.attrib)=={'cx','cy','r'}:
            item=tuple(round(float(e.attrib[k]),4) for k in ('cx','cy','r'))
            if item in circles: raise ValueError('Duplicate node')
            circles.add(item)
        elif e.tag=='path' and set(e.attrib)=={'d'}:
            m=re.fullmatch(r'M (-?\d+\.\d+) (-?\d+\.\d+) L (-?\d+\.\d+) (-?\d+\.\d+)',e.attrib['d'])
            if not m: raise ValueError('Unexpected path syntax')
            a,b,c,d=map(float,m.groups())
            item=tuple(sorted(((round(a,4),round(b,4)),(round(c,4),round(d,4)))))
            if item in segments: raise ValueError('Duplicate stroke')
            segments.add(item)
        else: raise ValueError('Unknown primitive')
    return frozenset(circles),frozenset(segments)

def inverse(table,value):
    for k,v in table.items():
        if v==value:return k
    raise ValueError('Reserved or invalid occupancy')

def decode(svg):
    nodes,edges=signature(svg)
    def occupancy(row):
        return sum(bit for bit,side in SIDES if (side*LANE,round(row*PITCH,4),SMALL) in nodes)
    cap=sum(bit for bit,side in SIDES if tuple(sorted(((0.,0.),(side*CAP,0.)))) in edges)
    context=occupancy(0)
    c=Clause(inverse(MOOD,cap),inverse(PRED,occupancy(1)),inverse(ENTITY,occupancy(3)),
             inverse(STATE,occupancy(2)),inverse(STATE,occupancy(4)),bool(context&1),bool(context&2))
    # All connections, fixed nodes and labels-free primitive positions must match.
    # Geometry with an unexpected mark or a missing attachment is rejected.
    if signature(glyph(c).svg(STROKE))!=(nodes,edges):
        raise ValueError('Incorrect, missing or surplus geometry')
    return c

def verify():
    legal=0;invalid=0;seen=set()
    for args in product(MOOD,PRED,ENTITY,STATE,STATE,(False,True),(False,True)):
        c=Clause(*args)
        try:check(c)
        except ValueError:
            invalid+=1; continue
        g=glyph(c); s=g.svg(STROKE)
        validate(g,str(c),STROKE)
        for x,y,r in g.nodes.values():
            if r and (x not in (-LANE,0,LANE) or abs(y/PITCH-round(y/PITCH))>1e-8):
                raise AssertionError('Off-grid node')
        sig=signature(s)
        assert sig not in seen
        seen.add(sig)
        assert decode(s)==c
        legal+=1
    sample=glyph(FULL).svg(STROKE)
    tree=ET.fromstring(sample)
    for index in range(len(tree)):
        copy=ET.fromstring(sample);del copy[index]
        # Removing a legal optional feature can produce a valid different
        # inscription; if so its meaning must be different, never unnoticed.
        try: other=decode(ET.tostring(copy,encoding='unicode'))
        except ValueError:continue
        assert other!=FULL
    assert STROKE==.13
    print(f'{legal} unique legal clauses decoded from exact geometry and checked for clearance; {invalid} unsupported combinations rejected.')
    return legal,invalid

BASE = Clause('command','set','construct','active')
FULL = replace(BASE,precondition='dormant',authorization_asserted=True,immediate=True)

def page(w,h,title,sub):
    return [svg_begin(w,h,title,sub),rect(0,0,w,h,BG),
            t(50,53,'NECROTEK / AXIAL SEMANTIC STUDY 01',17,700,ACCENT),
            t(50,99,title,42,700,INK),t(52,132,sub,17,400,MUTED)]

def comparison():
    w,h=1360,585
    out=page(w,h,'One compound, expanding meaning','Add a target condition and command metadata without repeating the predicate or entity root.')
    cards=[
      ('Activate construct', 'SET • active • construct', BASE),
      ('Activate dormant construct','+ dormant target condition',replace(BASE,precondition='dormant')),
      ('Activate immediately','+ immediate command',replace(BASE,precondition='dormant',immediate=True)),
      ('Authorized command','+ authorization asserted',FULL)]
    for i,(title,sub,c) in enumerate(cards):
        x=50+i*317;y=165;cw=299
        out += [rect(x,y,cw,365,CARD,BORDER,12),
                t(x+18,y+34,title,18,700,INK),t(x+18,y+58,sub,14,400,MUTED),
                block(glyph(c),x+cw/2,y+94,55,INK,STROKE)]
    out += [t(50,563,'Same two axial anchors and 1.025U row pitch in every state. Each new feature contributes one explicit distinction.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def anatomy():
    w,h=1160,750
    out=page(w,h,'Anatomy of an integrated semantic clause','Command: set a construct to active, requiring dormant state; immediate; authorization asserted.')
    out += [rect(50,160,1060,540,CARD,BORDER,12)]
    cx,gy,u=580,235,88
    # Pale construction guides mark exact row/lane coordinates; not glyph features.
    for side in (-1,0,1):
        x=cx+side*LANE*u
        out.append(line(x,gy-34,x,gy+H*u+25,'#345449',1,'4 5'))
    for row in range(5):
        y=gy+row*PITCH*u
        out.append(line(cx-177,y,cx+177,y,'#345449',1,'4 5'))
    out.append(block(glyph(FULL),cx,gy,u,INK,STROKE))
    for row,side,heading,detail in [
        (0,-1,'Authorization','Assertion, not authentication'),
        (0,1,'Timing','Immediate'),
        (1,-1,'Predicate root','SET: establish a desired state'),
        (2,-1,'Shared relation','ACTIVE: desired state'),
        (3,-1,'Entity root','CONSTRUCT category'),
        (4,1,'Target condition','DORMANT prior to operation')]:
        y=gy+row*PITCH*u
        x=93 if side==-1 else 810
        out += [t(x,y-9,heading,20,700,ACCENT),t(x,y+16,detail,14,400,MUTED)]
    out += [t(810,gy+PITCH*u-9,'Header topology',20,700,ACCENT),
            t(810,gy+PITCH*u+16,'Full bar: command',14,400,MUTED),
            t(810,gy+2*PITCH*u-9,'Central connection',20,700,ACCENT),
            t(810,gy+2*PITCH*u+16,'Predicate → target',14,400,MUTED),
            t(580,670,'Primary node Ø1U • lateral nodes Ø0.55U • stroke 0.13U • lanes ±1.35U',15,400,MUTED,'middle')]
    return ''.join(out)+'</svg>'

def contrasts():
    w,h=1270,855
    out=page(w,h,'Relationships, not word substitution','All forms use the same role positions; the property and entity have reusable meanings.')
    cards=[
      ('Activate construct','COMMAND • SET • ACTIVE',BASE),
      ('Deactivate construct','COMMAND • SET • DORMANT',replace(BASE,property='dormant')),
      ('Maintain active construct','COMMAND • HOLD • ACTIVE',replace(BASE,predicate='hold')),
      ('Inspect construct','COMMAND • OBSERVE',Clause('command','observe','construct')),
      ('Construct is dormant','ASSERT • STATE • DORMANT',Clause('assert','state','construct','dormant')),
      ('Is construct dormant?','QUERY • STATE • DORMANT',Clause('query','state','construct','dormant'))]
    for i,(label,sub,c) in enumerate(cards):
        x=50+(i%3)*390;y=165+(i//3)*320;cw=370
        out += [rect(x,y,cw,300,CARD,BORDER,12),
                t(x+19,y+32,label,20,700,INK),t(x+19,y+55,sub,14,400,MUTED),
                block(glyph(c),x+cw/2,y+83,45,INK,STROKE)]
    out += [t(50,830,'A state is not negation. “Deactivate” means set dormant; inquiry is distinct from command and assertion.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

if __name__=='__main__':
    verify()
    for name,content in [('semantic-composition.svg',comparison()),('semantic-anatomy.svg',anatomy()),('semantic-contrasts.svg',contrasts())]:
        ET.fromstring(content)
        (OUT/name).write_text(content+'\n',encoding='utf-8')
        print('Wrote',name)
