"""Axial semantic study 03: document-local identity and reference.
Original geometry. Python 3.10+, standard library only."""
from dataclasses import dataclass, replace
from copy import copy
from itertools import product
from pathlib import Path
from xml.etree import ElementTree as ET
import random

from generate_design import Glyph, validate, svg_begin, rect, t, block
from generate_semantic import (PITCH, LANE, STROKE, SMALL, CAP, SIDES, MOOD,
    PRED, STATE, BG, CARD, BORDER, INK, MUTED, ACCENT, signature, inverse,
    Clause, check as check_unary, glyph as old_unary, ENTITY as OLD_ENTITY)
from generate_relations import (ENTITY, REL, Relation, check as check_relation,
    glyph as old_relation, leaf, segment, NOTCH, FORK)

OUT = Path(__file__).resolve().parent
PROFILE = 'axial-semantic@0.1-study3'
INNER = .22
RAIL = -2.72
LIP = .25
PAD = .75
MAX_ADDRESS = 2**64 - 1

@dataclass(frozen=True)
class Ref:
    address: int

@dataclass(frozen=True)
class Definition:
    address: int
    category: str

# Clause and Relation retain their existing dataclass structure; participant
# fields now also accept Ref in this profile. Categories and Ref are distinct.
def digits(address):
    if type(address) is not int or not 0 <= address <= MAX_ADDRESS:
        raise ValueError('Address must be an unsigned 64-bit integer')
    return [int(d, 16) for d in format(address, 'x')]

def category(p):
    if isinstance(p, Ref):
        digits(p.address)
        return 'entity'
    if not isinstance(p, str) or p not in ENTITY:
        raise ValueError('Unknown participant')
    return p

def fields(c):
    if isinstance(c, Definition):
        digits(c.address)
        if not isinstance(c.category, str) or c.category not in ENTITY:
            raise ValueError('A definition requires a category')
        return [Ref(c.address), c.category]
    if isinstance(c, Clause):
        category(c.target)
        check_unary(replace(c, target='entity'))
        return [c.target]
    if isinstance(c, Relation):
        values = [c.first, c.second] + ([c.theme] if c.theme is not None else [])
        normalized = [category(p) for p in values]
        check_relation(replace(c,first=normalized[0],second=normalized[1],
            theme=normalized[2] if len(values)==3 else None))
        return values
    raise ValueError('Unknown compound')

def rail(g, first, last):
    a = first*PITCH-PAD; b = last*PITCH+PAD
    g.line(RAIL,a,RAIL,b).line(RAIL,a,RAIL+LIP,a).line(RAIL,b,RAIL+LIP,b)

def add_field(g, p, row, prev):
    modes = [divmod(d,4) for d in digits(p.address)] if isinstance(p, Ref) else [ENTITY[p]]
    first = f'r{row}'
    start = row
    for left,right in modes:
        name = f'r{row}'
        g.node(name,0,row*PITCH,.5).edge(prev,name)
        if isinstance(p,Ref):
            g.node(name+'-inner',0,row*PITCH,INNER)
        leaf(g,name,row,-1,left)
        leaf(g,name,row,1,right)
        prev=name
        row+=2
    if len(modes)>1:rail(g,start,row-2)
    return first,prev,row

def address_glyph(p):
    category(p)
    g=Glyph();g.node('head',0,0)
    _,last,row=add_field(g,p,1,'head')
    g.h=(row-1)*PITCH
    g.node('tail',0,g.h).edge(last,'tail')
    return g

def glyph(c):
    values=fields(c)
    g=Glyph();g.node('head',0,0)
    row=1;prev='head'; locations=[]
    if not isinstance(c,Definition):
        g.node('predicate',0,PITCH,.5).edge('head','predicate')
        prev='predicate';row=3
        fam=PRED[c.predicate] if isinstance(c,Clause) else REL[c.relation][0]
        for bit,side in SIDES:
            if MOOD[c.mood]&bit:g.line(0,0,side*CAP,0)
            if c.authorization_asserted if side==-1 else c.immediate:
                g.node('context'+str(side),side*LANE,0,SMALL)
            if fam&bit:leaf(g,'predicate',1,side,1)
    for p in values:
        start=row
        first,last,row=add_field(g,p,row,prev)
        locations.append((first,last,start,row-2))
        prev=last
    g.h=(row-1)*PITCH;g.node('tail',0,g.h).edge(prev,'tail')
    if isinstance(c,Clause):
        a='predicate';b=locations[0][0];mid=2;mask=STATE[c.property]
        condition=STATE[c.precondition]
        for bit,side in SIDES:
            if condition&bit:
                k='condition'+str(side);g.node(k,side*LANE,g.h,SMALL).edge(prev,k)
    elif isinstance(c,Relation):
        a=locations[0][1];b=locations[1][0]
        mid=locations[0][3]+1;mask=REL[c.relation][1]
    else:
        return g
    for bit,side in SIDES:
        if mask&bit:
            k='bridge'+str(side);g.node(k,side*LANE,mid*PITCH,SMALL).edge(a,k).edge(k,b)
    return g

def decode(svg):
    nodes,edges=signature(svg)
    rows=sorted(round(y/PITCH) for x,y,r in nodes if x==0 and r==.5)
    if not rows or rows!=list(range(1,2*len(rows),2)):
        raise ValueError('Primary anchors must occupy consecutive odd rows')
    def is_ref(row):return (0,round(row*PITCH,4),INNER) in nodes
    def occupancy(row):
        return sum(bit for bit,side in SIDES if (side*LANE,round(row*PITCH,4),SMALL) in nodes)
    def modes(row):
        y=round(row*PITCH,4); result=[]
        for _,side in SIDES:
            features=((side*LANE,y,SMALL) in nodes,
                segment((side*.5,y),(side*NOTCH,y)) in edges,
                segment((side*.5,y),(side*FORK,y)) in edges)
            if sum(features)>1:raise ValueError('Conflicting port features')
            result.append(next((i+1 for i,v in enumerate(features) if v),0))
        return tuple(result)
    groups={}
    occupied=set()
    for a,b in edges:
        if a[0]!=RAIL or b[0]!=RAIL:continue
        first=round((a[1]+PAD)/PITCH);last=round((b[1]-PAD)/PITCH)
        span=set(range(first,last+1,2))
        if last<=first or (last-first)%2 or not span<=set(rows) or span&occupied or not all(is_ref(r) for r in span):
            raise ValueError('Invalid reference rail')
        occupied|=span; groups[first]=last
    cap=sum(bit for bit,side in SIDES if segment((0,0),(side*CAP,0)) in edges)
    start=1 if not cap else 3
    parts=[]; spans=[]
    row=start
    while row<=rows[-1]:
        if is_ref(row):
            end=groups.get(row,row)
            ds=[4*modes(r)[0]+modes(r)[1] for r in range(row,end+1,2)]
            if len(ds)>1 and ds[0]==0:raise ValueError('Noncanonical address')
            n=0
            for d in ds:n=16*n+d
            digits(n); p=Ref(n)
        else:
            end=row;p=inverse(ENTITY,modes(row))
        parts.append(p);spans.append((row,end));row=end+2
    if not cap:
        if len(parts)!=2 or not isinstance(parts[0],Ref) or not isinstance(parts[1],str):
            raise ValueError('Expected reference definition')
        c=Definition(parts[0].address,parts[1])
    else:
        mood=inverse(MOOD,cap);fam=occupancy(1);ctx=occupancy(0)
        auth=bool(ctx&1);now=bool(ctx&2)
        if len(parts)==1:
            c=Clause(mood,inverse(PRED,fam),parts[0],inverse(STATE,occupancy(2)),
                inverse(STATE,occupancy(spans[0][1]+1)),auth,now)
        elif len(parts) in (2,3):
            bridge=occupancy(spans[0][1]+1)
            rel=next((k for k,v in REL.items() if v[:2]==(fam,bridge)),None)
            if rel is None:raise ValueError('Reserved relation')
            c=Relation(mood,rel,*parts[:2],parts[2] if len(parts)==3 else None,auth,now)
        else:raise ValueError('Unsupported participant count')
    if signature(glyph(c).svg(STROKE))!=(nodes,edges):
        raise ValueError('Incorrect reference geometry')
    return c

def resolve_document(compounds):
    """Validate definition-before-use; retain material identity and category.
    Different handles need not denote physically different entities."""
    catalog={}
    for c in compounds:
        values=fields(c)
        if isinstance(c,Definition):
            if c.address in catalog:raise ValueError('Address already defined')
            catalog[c.address]=c.category
        else:
            for p in values:
                if isinstance(p,Ref) and p.address not in catalog:
                    raise ValueError('Undefined reference')
    return catalog

def geometry_check(g):
    # Inner/outer rings are deliberately concentric; exclude inner rings from
    # the generic disjoint-circle checker and prove their annular clearance.
    assert .5-INNER-STROKE>=.12
    outer=copy(g);outer.nodes={k:v for k,v in g.nodes.items() if not k.endswith('-inner')}
    validate(outer,'identity',STROKE)
    for x,y,r in g.nodes.values():
        if r and (x not in (-LANE,0,LANE) or abs(y/PITCH-round(y/PITCH))>1e-8):
            raise AssertionError('Off-grid node')

def verify():
    seen={}
    def test(c):
        g=glyph(c);s=g.svg(STROKE);sig=signature(s)
        assert decode(s)==c
        assert sig not in seen or seen[sig]==c
        seen[sig]=c
        geometry_check(g)
    for i in list(range(256))+[256,65535,2**32,MAX_ADDRESS]:
        test(Definition(i,'construct'))
        test(Clause('command','set',Ref(i),'active','dormant',True,True))
    for p,q in product([Ref(0),Ref(1),Ref(4),Ref(20),Ref(255),'system'],repeat=2):
        test(Relation('assert','direct',p,q))
        test(Relation('command','transfer',p,q,Ref(20),True,True))
    rng=random.Random(203)
    for _ in range(100):
        p,q,r=[Ref(rng.randrange(2**rng.randrange(1,65))) for i in range(3)]
        test(Relation('assert','transfer',p,q,r))
    # Preserve old geometry, across all category-only legal schemas.
    old_count=0
    for args in product(MOOD,PRED,OLD_ENTITY,STATE,STATE,(False,True),(False,True)):
        c=Clause(*args)
        try:check_unary(c)
        except ValueError:continue
        assert signature(glyph(c).svg(STROKE))==signature(old_unary(c).svg(STROKE))
        old_count+=1
    for rel in REL:
        for args in product(MOOD,ENTITY,ENTITY,ENTITY if rel=='transfer' else [None],(False,True),(False,True)):
            mood,a,b,theme,auth,now=args;c=Relation(mood,rel,a,b,theme,auth,now)
            try:check_relation(c)
            except ValueError:continue
            assert signature(glyph(c).svg(STROKE))==signature(old_relation(c).svg(STROKE))
            old_count+=1
    assert resolve_document([Definition(3,'construct'),Definition(9,'individual'),Relation('assert','direct',Ref(9),Ref(3))])=={3:'construct',9:'individual'}
    for bad in [[Definition(1,'entity'),Definition(1,'system')],
        [Clause('query','state',Ref(1),'active')], [Definition(-1,'entity')],
        [Definition(2**64,'entity')],[Definition(True,'entity')]]:
        try:resolve_document(bad)
        except ValueError:pass
        else:raise AssertionError('Invalid document accepted')
    print(f'{len(seen)} distinct reference compounds round-tripped; {old_count} legacy semantic geometries unchanged.')

def page(w,h,title,sub):
    return [svg_begin(w,h,title,sub),rect(0,0,w,h,BG),
        t(48,49,'NECROTEK / AXIAL SEMANTIC STUDY 03',17,700,ACCENT),
        t(48,96,title,40,700,INK),t(48,130,sub,17,400,MUTED)]

def atlas():
    w,h=1300,640
    out=page(w,h,'Identity is not a quantity','A double ring identifies an address. The four familiar port states remain on the established grid.')
    items=[('CATEGORY','Construct','construct'),('ADDRESS 0','Single root',Ref(0)),('ADDRESS 3','Single root',Ref(3)),
           ('ADDRESS 9','Single root',Ref(9)),('ADDRESS 20','Two grouped roots',Ref(20)),('ADDRESS 255','Two grouped roots',Ref(255))]
    for i,(title,sub,p) in enumerate(items):
        x=48+(i%3)*410;y=161+(i//3)*220;cw=392
        out += [rect(x,y,cw,202,CARD,BORDER,12),t(x+16,y+27,title,17,700,INK),t(x+16,y+48,sub,13,400,MUTED),
            block(address_glyph(p),x+cw/2,y+62,32,INK,STROKE)]
    out += [t(48,621,'Addresses use radix 16; these decimal labels are explanatory only. Multi-root addresses carry a left scope rail.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def composition():
    w,h=1400,650
    out=page(w,h,'Introduce once, refer repeatedly','Definitions bind local addresses to categories; later clauses reuse the addresses rather than their descriptions.')
    items=[('Bind @3','Construct',Definition(3,'construct')),('Bind @9','Individual',Definition(9,'individual')),
        ('Assert','@9 directs @3',Relation('assert','direct',Ref(9),Ref(3))),
        ('Command','Set @3 active',Clause('command','set',Ref(3),'active')),
        ('Query','Is @3 dormant?',Clause('query','state',Ref(3),'dormant'))]
    for i,(title,sub,c) in enumerate(items):
        x=48+i*262;y=165;cw=244
        out += [rect(x,y,cw,425,CARD,BORDER,12),t(x+cw/2,y+34,title,19,700,INK,'middle'),
              t(x+cw/2,y+58,sub,16,400,MUTED,'middle'),block(glyph(c),x+cw/2,y+90,39,INK,STROKE)]
    out += [t(48,625,'No repeated category required. Address numbers in the labels are local handles, not numerical measurements.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def scope():
    w,h=1080,650
    out=page(w,h,'Scope disambiguates consecutive roots','The same double-ring vocabulary can represent adjacent participants or an extended address.')
    items=[('@1 directs @4','Two independent single-root participants',Relation('assert','direct',Ref(1),Ref(4))),
        ('@20 directs @4','A grouped address followed by one participant',Relation('assert','direct',Ref(20),Ref(4)))]
    for i,(title,sub,c) in enumerate(items):
        x=48+i*500;y=166;cw=482
        out += [rect(x,y,cw,425,CARD,BORDER,12),t(x+cw/2,y+35,title,20,700,INK,'middle'),
              t(x+cw/2,y+60,sub,15,400,MUTED,'middle'),block(glyph(c),x+cw/2,y+83,39,INK,STROKE)]
    out += [t(48,625,'The rail groups digits, not participants. Omit the rail only for a single-root address.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

if __name__=='__main__':
    verify()
    for name,source in [('identity-atlas.svg',atlas()),('identity-composition.svg',composition()),('identity-scope.svg',scope())]:
        ET.fromstring(source);(OUT/name).write_text(source+'\n',encoding='utf-8');print('Wrote',name)
