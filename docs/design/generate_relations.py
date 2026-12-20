"""Axial semantic study 02 — typed multi-entity relations, original geometry.
Requires study 01 revision R1 (full header = command). Python 3.10+."""
from dataclasses import dataclass, replace
from itertools import product
from pathlib import Path
from xml.etree import ElementTree as ET
from generate_design import Glyph, validate, svg_begin, rect, t, line, block
from generate_semantic import (PITCH, LANE, STROKE, SMALL, CAP, SIDES, MOOD,
    BG, CARD, BORDER, INK, MUTED, ACCENT, signature, inverse, decode as decode_unary,
    glyph as unary_glyph, BASE as UNARY_BASE)

OUT=Path(__file__).resolve().parent
PROFILE='axial-semantic@0.1-study2'
assert MOOD=={'command':3,'query':2,'assert':1}
# Pair of left/right endpoint topologies: zero=absent, one=ring, two=notch, three=fork.
# The first four categories retain study 01's exact field geometry.
ENTITY={
    'entity':(0,0), 'construct':(1,0), 'system':(0,1), 'installation':(1,1),
    'individual':(2,0), 'location':(0,2), 'dynasty':(2,2), 'event':(1,2),
    'knowledge':(2,1), 'energy':(3,0),
}
NOTCH=.98; FORK=.90; SPREAD=.205
# Top predicate family (side rings), shared A/B bridge occupancy, participant roles.
REL={
    'associate':(0,0,('entity','associate')),
    'belong':(0,1,('member','group')),
    'locate':(0,2,('located entity','location')),
    'possess':(0,3,('possessor','possessed entity')),
    'direct':(1,0,('director','directed entity')),
    'authorize':(1,1,('authorizing entity','authorized entity')),
    'know':(2,0,('knower','known entity')),
    'remember':(2,1,('remembering entity','remembered entity')),
    'perceive':(2,2,('perceiver','perceived entity')),
    'transfer':(3,0,('source','recipient','transferred entity')),
}
COMMANDABLE={'direct','authorize','transfer'}

@dataclass(frozen=True)
class Relation:
    mood:str
    relation:str
    first:str
    second:str
    theme:str|None=None
    authorization_asserted:bool=False
    immediate:bool=False

def check(c):
    if c.mood not in MOOD or c.relation not in REL or c.first not in ENTITY or c.second not in ENTITY:
        raise ValueError('Unknown mood, relation or entity category')
    if (c.theme is not None)!=(c.relation=='transfer'):
        raise ValueError('Transfer requires a third participant; other relations have two')
    if c.theme is not None and c.theme not in ENTITY:raise ValueError('Unknown theme category')
    if c.mood=='command' and c.relation not in COMMANDABLE:
        raise ValueError('Command not defined for this relation')
    if type(c.authorization_asserted) is not bool or type(c.immediate) is not bool:
        raise ValueError('Metadata flags must be boolean')
    if c.mood!='command' and (c.authorization_asserted or c.immediate):
        raise ValueError('Command metadata on a non-command')

def leaf(g,root,row,side,mode):
    y=row*PITCH; x=side*LANE
    if mode==0:return
    if mode==1:
        k=f'{root}-leaf-{side}';g.node(k,x,y,SMALL).edge(root,k)
    elif mode==2:
        g.line(side*.5,y,side*NOTCH,y)
    elif mode==3:
        g.line(side*.5,y,side*FORK,y)
        g.line(side*FORK,y,x,y-SPREAD).line(side*FORK,y,x,y+SPREAD)
    else:raise ValueError('Unknown endpoint')

def glyph(c):
    check(c)
    fam,bridge,roles=REL[c.relation]
    participants=[c.first,c.second]+([c.theme] if c.theme is not None else [])
    h=(2+2*len(participants))*PITCH
    g=Glyph(h);g.node('head',0,0).node('predicate',0,PITCH,.5)
    prev='predicate'
    for i,entity in enumerate(participants):
        row=3+2*i;name=f'entity{i}'
        g.node(name,0,row*PITCH,.5).edge(prev,name)
        for (_,side),mode in zip(SIDES,ENTITY[entity]):leaf(g,name,row,side,mode)
        prev=name
    g.node('tail',0,h).edge(prev,'tail').edge('head','predicate')
    for bit,side in SIDES:
        if MOOD[c.mood]&bit:g.line(0,0,side*CAP,0)
        if c.authorization_asserted if side==-1 else c.immediate:
            g.node('context'+str(side),side*LANE,0,SMALL)
        if fam&bit:leaf(g,'predicate',1,side,1)
        if bridge&bit:
            k='relation'+str(side);g.node(k,side*LANE,4*PITCH,SMALL)
            g.edge('entity0',k).edge(k,'entity1')
    return g

def segment(a,b):
    return tuple(sorted((tuple(round(v,4) for v in a),tuple(round(v,4) for v in b))))

def decode(svg):
    nodes,edges=signature(svg)
    def occupancy(row):
        return sum(bit for bit,side in SIDES if (side*LANE,round(row*PITCH,4),SMALL) in nodes)
    def entity(row):
        y=round(row*PITCH,4); modes=[]
        for bit,side in SIDES:
            ring=(side*LANE,y,SMALL) in nodes
            notch=segment((side*.5,y),(side*NOTCH,y)) in edges
            fork=segment((side*.5,y),(side*FORK,y)) in edges
            if sum((ring,notch,fork))>1:raise ValueError('Conflicting port features')
            modes.append(1 if ring else 2 if notch else 3 if fork else 0)
        return inverse(ENTITY,tuple(modes))
    count=sum(1 for x,y,r in nodes if x==0 and r==.5)
    if count not in (3,4):raise ValueError('Invalid relation arity')
    cap=sum(bit for bit,side in SIDES if segment((0,0),(side*CAP,0)) in edges)
    fam=occupancy(1); bridge=occupancy(4); ctx=occupancy(0)
    key=next((k for k,v in REL.items() if v[:2]==(fam,bridge)),None)
    if key is None:raise ValueError('Reserved family/subtype')
    c=Relation(inverse(MOOD,cap),key,entity(3),entity(5),entity(7) if count==4 else None,bool(ctx&1),bool(ctx&2))
    if signature(glyph(c).svg(STROKE))!=(nodes,edges):raise ValueError('Incorrect relation geometry')
    return c

def verify():
    seen=set();legal=invalid=0
    for rel in REL:
        themes=ENTITY if rel=='transfer' else [None]
        for args in product(MOOD,ENTITY,ENTITY,themes,(False,True),(False,True)):
            mood,a,b,theme,auth,now=args
            c=Relation(mood,rel,a,b,theme,auth,now)
            try:check(c)
            except ValueError:
                invalid+=1;continue
            g=glyph(c);svg=g.svg(STROKE);sig=signature(svg)
            assert sig not in seen;seen.add(sig)
            assert decode(svg)==c
            validate(g,str(c),STROKE)
            for x,y,r in g.nodes.values():
                if r and (x not in (-LANE,0,LANE) or abs(y/PITCH-round(y/PITCH))>1e-8):
                    raise AssertionError('Off-grid node')
            legal+=1
    # The primary count separates old unary property clauses from relational ones.
    try:decode(unary_glyph(UNARY_BASE).svg(STROKE))
    except ValueError:pass
    else:raise AssertionError('Unary interpreted as multi-entity')
    try:decode_unary(glyph(TRANSFER).svg(STROKE))
    except ValueError:pass
    else:raise AssertionError('Multi-entity interpreted as unary')
    for c in [replace(TRANSFER,theme=None),replace(BELONG,theme='energy'),replace(BELONG,mood='command')]:
        try:glyph(c)
        except ValueError:pass
        else:raise AssertionError('Unsupported structure accepted')
    # Revise endpoint mapping only by extension; existing four categories remain identical.
    from generate_semantic import ENTITY as old
    for k,mask in old.items():assert ENTITY[k]==(int(bool(mask&1)),int(bool(mask&2)))
    print(f'{legal:,} unique legal multi-entity compounds decoded; {invalid:,} unsupported combinations rejected; grid and straight-geometry checks passed.')
    return legal,invalid

BELONG=Relation('assert','belong','construct','dynasty')
DIRECT=Relation('assert','direct','individual','construct')
LOCATE=Relation('assert','locate','construct','location')
REMEMBER=Relation('assert','remember','individual','event')
POSSESS=Relation('assert','possess','individual','knowledge')
TRANSFER=Relation('assert','transfer','system','system','energy')

def page(w,h,title,sub):
    return [svg_begin(w,h,title,sub),rect(0,0,w,h,BG),
            t(50,53,'NECROTEK / AXIAL SEMANTIC STUDY 02',17,700,ACCENT),
            t(50,99,title,42,700,INK),t(52,132,sub,17,400,MUTED)]

def examples():
    w,h=1320,1050
    out=page(w,h,'Relationships between entities','A predicate selects a role schema; participant order and shared connections convey the relationship.')
    cards=[
        ('A construct belongs to a dynasty','ASSOCIATION • BELONG',BELONG),
        ('An individual directs a construct','CONTROL • DIRECT',DIRECT),
        ('A construct exists in a location','ASSOCIATION • LOCATED IN',LOCATE),
        ('An individual remembers an event','COGNITION • REMEMBER',REMEMBER),
        ('An individual possesses knowledge','ASSOCIATION • POSSESS',POSSESS),
        ('A system transfers energy to a system','EXCHANGE • TRANSFER',TRANSFER)]
    # Use a fixed top and scale so anchor rows align even with a longer transfer.
    for i,(title,sub,c) in enumerate(cards):
        x=50+(i%3)*410;y=163+(i//3)*430;cw=392
        out += [rect(x,y,cw,412,CARD,BORDER,12),t(x+15,y+33,title,18,700,INK),
                t(x+15,y+57,sub,13,400,MUTED),block(glyph(c),x+cw/2,y+93,36,INK,STROKE)]
    out += [t(50,1035,'Category roots do not assert unique identities, rank, quantity or temporal tense.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def roles():
    w,h=1280,780
    out=page(w,h,'Ordered participants establish roles','The same two entity categories can produce distinct directional relationships when their positions are exchanged.')
    samples=[('Individual directs construct',DIRECT),('Construct directs individual',replace(DIRECT,first='construct',second='individual')),
             ('Transfer energy',replace(TRANSFER,mood='command',immediate=True))]
    for i,(name,c) in enumerate(samples):
        x=50+395*i;y=165;cw=377;cx=x+123;gy=y+88;u=54
        out += [rect(x,y,cw,566,CARD,BORDER,12),t(x+16,y+34,name,19,700,INK),
                block(glyph(c),cx,gy,u,INK,STROKE)]
        labels=[('Predicate',c.relation.upper())]+[(role.capitalize(),v.upper()) for role,v in zip(REL[c.relation][2],[c.first,c.second,c.theme])]
        for j,(label,value) in enumerate(labels):
            yy=gy+(1+2*j)*PITCH*u
            out += [t(x+232,yy-3,label,14,700,ACCENT),t(x+232,yy+16,value,14,400,MUTED)]
    out += [t(50,757,'Role order is part of the grammar, not a claim that a reversed relationship is true. Transfer has one additional theme anchor.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def categories():
    w,h=1400,635
    out=page(w,h,'Entity categories reuse endpoint geometry','An unchanged central node identifies the participant. Left and right ports carry absent, ring, notch or fork topology.')
    for i,(kind,modes) in enumerate(ENTITY.items()):
        x=50+(i%5)*265;y=163+(i//5)*207;cw=247
        out += [rect(x,y,cw,187,CARD,BORDER,12),t(x+cw/2,y+31,kind.upper(),17,700,INK,'middle')]
        g=Glyph(2*PITCH);g.node('entity',0,PITCH,.5).node('head',0,0).node('tail',0,2*PITCH).edge('head','entity').edge('entity','tail')
        for (_,side),mode in zip(SIDES,modes):leaf(g,'entity',1,side,mode)
        out += [block(g,x+cw/2,y+48,48,INK,STROKE),t(x+cw/2,y+168,('absent','ring','notch','fork')[modes[0]]+' / '+('absent','ring','notch','fork')[modes[1]],13,400,MUTED,'middle')]
    out += [t(50,605,'First four categories are unchanged from study 01. New endpoint topologies and meanings are provisional.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

if __name__=='__main__':
    verify()
    for name,source in [('relational-compounds.svg',examples()),('relational-roles.svg',roles()),('relational-entities.svg',categories())]:
        ET.fromstring(source);(OUT/name).write_text(source+'\n',encoding='utf-8');print('Wrote',name)
