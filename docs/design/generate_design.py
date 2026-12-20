"""Generate the original NWS-0.1 primitive atlas and composition studies.
Run: python3 generate_design.py
No third-party dependencies. Coordinates are multiples of U, the primary node diameter.
"""
from pathlib import Path
from math import hypot
from html import escape

OUT = Path(__file__).resolve().parent

# Glyphs are graph-like: nodes are (x, y, radius); radius zero denotes an attachment port.
# Strokes terminate on the perimeter of circular nodes instead of passing through them.
class Glyph:
    def __init__(self, h=0):
        self.h=h; self.nodes={}; self.edges=[]; self.paths=[]; self.lines=[]
    def node(self, name, x, y, r=0):
        if name in self.nodes: raise ValueError(f"duplicate node {name}")
        self.nodes[name]=(x,y,r); return self
    def edge(self,a,b):
        self.edges.append((a,b)); return self
    def line(self,x,y,a,b):
        if (x,y)==(a,b): raise ValueError("zero-length line")
        self.lines.append((x,y,a,b)); return self
    def path(self,d): self.paths.append(d); return self
    def geometry(self):
        result=[]
        for x,y,r in self.nodes.values():
            if r: result.append(('circle',x,y,r))
        for a,b in self.edges:
            ax,ay,ar=self.nodes[a]; bx,by,br=self.nodes[b]
            dx,dy=bx-ax,by-ay; distance=hypot(dx,dy)
            if distance<=ar+br+0.015: raise ValueError(f"overlapping connected nodes {a} {b}")
            ux,uy=dx/distance,dy/distance
            result.append(('line',ax+ar*ux,ay+ar*uy,bx-br*ux,by-br*uy))
        result.extend(('line',*line) for line in self.lines)
        result.extend(('path',p) for p in self.paths)
        return result
    def svg(self,stroke=0.13):
        items=[f'<g fill="none" stroke="currentColor" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round">']
        for g in self.geometry():
            if g[0]=='circle':
                _,x,y,r=g; items.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="{r:.4f}"/>')
            elif g[0]=='line':
                _,x,y,a,b=g; items.append(f'<path d="M {x:.4f} {y:.4f} L {a:.4f} {b:.4f}"/>')
            else:items.append(f'<path d="{g[1]}"/>')
        items.append('</g>')
        return ''.join(items)

# The six original, semantically unassigned compound motifs.
# The top/bottom points are ports, not circles. Between words the port connection is broken.
def fork():
    g=Glyph(3.5)
    g.node('in',0,0).node('root',0,.8,.5).node('junction',0,2.05).node('exit',0,3.5)
    g.node('l',-1.35,1.65,.275).node('r',1.25,2.05,.275).node('low',-.78,2.9,.275)
    for a,b in [('in','root'),('root','junction'),('junction','exit'),('root','l'),('l','low'),('low','exit'),('junction','r')]:g.edge(a,b)
    g.line(.5,.8,1.1,.8)
    return g

def tie():
    g=Glyph(3.6)
    g.node('in',0,0).node('t',0,.75,.275).node('root',0,2.05,.5).node('out',0,3.6)
    g.node('lt',-1.38,.75,.275).node('lb',-1.38,2.05,.275).node('r',1.38,2.05,.275)
    g.node('low',.9,3.08,.275)
    for a,b in [('in','t'),('t','root'),('root','out'),('t','lt'),('lt','lb'),('lb','root'),('root','r'),('out','low')]:g.edge(a,b)
    g.line(.66,.75,1.1,.75).line(1.1,.75,1.1,1.22)
    return g

def zbrace():
    g=Glyph(3.3)
    g.node('in',0,0).node('top',0,.73,.275).node('centre',0,1.6,.16).node('bottom',0,2.62,.5).node('out',0,3.3)
    g.node('r',1.45,.94,.275).node('l',-1.45,1.6,.275).node('end',1.45,2.62,.275)
    for a,b in [('in','top'),('top','centre'),('centre','bottom'),('bottom','out'),('top','r'),('r','centre'),('centre','l'),('bottom','end')]:g.edge(a,b)
    g.line(-.8,2.62,-1.24,2.62).line(-1.24,2.62,-1.24,2.14)
    return g

def wedge():
    g=Glyph(3.55)
    g.node('in',0,0).node('top',0,.65,.275).node('root',0,2.0,.5).node('out',0,3.55)
    g.node('left',-1.48,1.35,.275).node('right',1.48,2.15,.275).node('tail',-.92,3.02,.275)
    for a,b in [('in','top'),('top','root'),('root','out'),('top','left'),('left','root'),('root','right'),('root','tail'),('tail','out')]:g.edge(a,b)
    g.line(.275,.65,.8,.65)
    return g

def partial():
    g=Glyph(3.7)
    g.node('in',0,0).node('top',0,.72,.5).node('mid',0,2.04,.275).node('out',0,3.7)
    g.node('r',1.22,1.34,.275).node('l',-1.3,2.04,.275).node('f',1.28,2.8,.19)
    for a,b in [('in','top'),('top','mid'),('mid','out'),('top','r'),('r','mid'),('mid','l')]:g.edge(a,b)
    # Open, upward arc intentionally centered below isolated secondary node; no implicit junction.
    g.path('M -1.22 3.07 A .47 .47 0 0 0 -.28 3.07')
    return g

def chain():
    g=Glyph(3.7)
    g.node('in',0,0).node('t',0,.65,.275).node('j',0,1.7,.16).node('root',0,2.88,.5).node('out',0,3.7)
    g.node('l',-1.23,1.31,.275).node('r',1.25,1.7,.275).node('rb',1.25,2.88,.275)
    for a,b in [('in','t'),('t','j'),('j','root'),('root','out'),('t','l'),('l','j'),('j','r'),('r','rb'),('rb','root')]:g.edge(a,b)
    g.line(-1.26,2.88,-.5,2.88)
    return g

def interlocked_original():
    # Experimental shared-anchor cluster. Unlike the modular specimens, this is not
    # merely a concatenation: three primary nodes share secondary bracing.
    g=Glyph(6.25)
    g.node('in',0,0).node('a',0,.75,.5).node('j1',0,1.75,.16)
    g.node('b',0,2.8,.5).node('j2',0,3.85,.16).node('c',0,5,.5).node('out',0,6.25)
    g.node('l1',-1.35,.95,.275).node('l2',-1.40,2.05,.275)
    g.node('l3',-1.28,3.35,.275).node('l4',-1.50,4.83,.275)
    g.node('r1',1.25,1.45,.275).node('r2',1.40,2.8,.275)
    g.node('r3',1.22,3.85,.275).node('r4',1.35,5,.275)
    for a,b in [('in','a'),('a','j1'),('j1','b'),('b','j2'),('j2','c'),('c','out'),
                ('a','l1'),('l1','l2'),('l2','j1'),('a','r1'),('r1','j1'),
                ('r1','b'),('b','r2'),('r2','r3'),('r3','j2'),
                ('j2','l3'),('l3','l4'),('l4','c'),('r3','r4'),('r4','c')]:
        g.edge(a,b)
    g.line(0,5.92,-.86,5.92)
    return g

def interlocked():
    # Revision 1: preserve original asymmetric topology; side nodes share
    # fixed vertical lanes at x=±1.35U and a common axial row grid.
    original=interlocked_original()
    g=Glyph(6.25)
    pitch=1.025
    first=.75
    rows={'a':0,'j1':1,'b':2,'j2':3,'c':4,
          'l1':0,'l2':1,'l3':3,'l4':4,
          'r1':1,'r2':2,'r3':3,'r4':4}
    for name,(x,y,r) in original.nodes.items():
        if name in rows:
            y=first+rows[name]*pitch
            x=-1.35 if name.startswith('l') else 1.35 if name.startswith('r') else 0
        g.node(name,x,y,r)
    for a,b in original.edges:
        g.edge(a,b)
    # The asymmetric notch remains; its length is half the side-lane offset
    # and it occupies the next row on the same axial grid.
    g.line(0,first+5*pitch,-.675,first+5*pitch)
    return g

INTERLOCKED={'I1':interlocked()}

MOTIFS={'F1':fork(),'F2':tie(),'F3':zbrace(),'F4':wedge(),'F5':partial(),'F6':chain()}

def t(x,y,s,size=16,weight=400,color='#142c27',anchor='start'):
    return f'<text x="{x}" y="{y}" font-family="Inter,Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(s)}</text>'
def rect(x,y,w,h,fill,stroke='none',rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'
def line(x,y,a,b,color,width=1,dash=None):
    return f'<path d="M{x} {y} L{a} {b}" stroke="{color}" stroke-width="{width}" fill="none"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def block(g,x,y,u,ink='#102821',stroke=.13):
    return f'<g transform="translate({x} {y}) scale({u})" color="{ink}">{g.svg(stroke)}</g>'
def svg_begin(w,h,title,desc):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>'

def primitive(name):
    g=Glyph()
    if name=='axis':
        g.line(0,-1.10,0,1.10)
    elif name=='primary':
        g.node('a',0,0,.5)
    elif name=='secondary':
        g.node('a',0,0,.275)
    elif name=='notch':
        g.line(0,-1.05,0,1.05).line(0,0,.66,0)
    elif name=='branch':
        g.node('axis',0,0).node('tip',1.18,-.63,.275).edge('axis','tip').line(0,-1.05,0,1.05)
    elif name=='cross':
        g.node('a',-1.2,0,.275).node('b',1.2,0,.275).node('j',0,0,.16).node('t',0,-1.05).node('d',0,1.05)
        for port in ['a','b','t','d']:g.edge(port,'j')
        # A central connection is intentionally represented as a small ring.
    elif name=='z':
        g.node('n1',-.92,-.78,.275).node('n2',.94,.78,.275)
        g.node('p1',.58,-.78).node('p2',-.58,.78)
        for a,b in [('n1','p1'),('p1','p2'),('p2','n2')]:g.edge(a,b)
    elif name=='triangle':
        g.node('a',0,-.91,.275).node('b',-1.18,.72,.275).node('c',.95,.53,.275)
        for a,b in [('a','b'),('b','c'),('c','a')]:g.edge(a,b)
    elif name=='arc':
        g.path('M -.77 -.15 A .77 .77 0 0 0 .77 -.15')
        g.line(0,.62,0,1.08)
    elif name=='detached':
        g.line(0,-1.1,0,1.1).node('a',.91,-.6,.19)
        g.line(0,.6,.66,.6)
    elif name=='junction':
        g.node('port',0,0,.16)
        for i,(x,y) in enumerate([(0,-1.1),(0,1.1),(-1.15,.72),(1.15,-.72)]):
            g.node(f'p{i}',x,y).edge('port',f'p{i}')
    elif name=='pass':
        g.line(0,-1.1,0,1.1).line(-1.15,.67,-.35,.2).line(.35,-.2,1.15,-.67)
    return g

def atlas():
    w,h=1500,1220
    out=[svg_begin(w,h,'Necrotek primitive atlas NWS-0.1','Original geometric component studies and two crossing conventions. No finalized glyph assignments.'),rect(0,0,w,h,'#f4f6f1')]
    out+=[t(68,65,'NECROTEK / NWS-0.1',18,700,'#34654e'),t(68,116,'Primitive atlas',47,700),t(70,152,'Proportional geometry • monochrome construction • candidate patterns, not alphabet assignments',18,400,'#52635a')]
    cards=[('axis','Axial spine','Primary reading path'),('primary','Primary node','Root-scale circle • diameter 1U'),('secondary','Secondary node','Smaller endpoint • diameter 0.55U'),('notch','Notch','Compact axial modifier'),('branch','Angular branch','Offset endpoint and attachment'),('cross','Cross-tie','Transverse relationship'),('z','Z-brace','Redirected structural link'),('triangle','Triangular brace','Three-node connection'),('arc','Open arc','Directional boundary candidate'),('detached','Detached feature','Aligned but deliberately unlinked'),('junction','Joined crossing','Explicit junction node'),('pass','Non-joining crossing','Clear interruption at crossing')]
    cw,ch=438,226
    for i,(kind,label,sub) in enumerate(cards):
        col=i%3; row=i//3; x=69+col*468;y=194+row*244
        out.append(rect(x,y,cw,ch,'#ffffff','#ccd7ce',14))
        out.append(t(x+20,y+34,label,21,700))
        out.append(t(x+20,y+60,sub,14,400,'#52635a'))
        out.append(line(x+cw/2,y+77,x+cw/2,y+203,'#d5dfd7',1,'5 5'))
        out.append(block(primitive(kind),x+cw/2,y+142,48))
    out.append(t(70,1201,'Construction unit: U = primary node diameter. Prototype stroke = 0.13U. Pale guide lines are non-glyph annotations.',15,400,'#52635a'))
    return ''.join(out)+'</svg>'

def word(keys):
    """Merge successive module ports; no line crosses the eventual word boundary."""
    y=0; parts=[]
    for k in keys:
        g=(MOTIFS | INTERLOCKED)[k]
        parts.append((g,y))
        y+=g.h
    return parts,y

def render_word(keys,x,y,u,ink,stroke=.13):
    parts,h=word(keys)
    return ''.join(block(g,x,y+dy*u,u,ink,stroke) for g,dy in parts),h*u

def specimen(keys_by_word,x,y,u,ink,stroke=.13,gap=1.8):
    out=[]; total=0
    for keys in keys_by_word:
        s,dy=render_word(keys,x,y+total,u,ink,stroke)
        out.append(s);total+=dy+(gap+stroke)*u
    return ''.join(out),total-(gap+stroke)*u

def studies():
    w,h=1500,1150
    out=[svg_begin(w,h,'Necrotek original compound studies','Six prototype motifs and three example compositions using connected words and preserved gaps.'),rect(0,0,w,h,'#0b1513')]
    ink='#d5f8db';muted='#91ae9b'; accent='#72cd91'
    out+=[t(66,59,'NECROTEK / NWS-0.1',18,700,accent),t(66,110,'Compound studies',45,700,ink),t(68,146,'Original motif combinations • experimental topology, not translated text',18,400,muted)]
    # The six motifs are shown to the left as construction reference.
    out.append(rect(66,180,604,852,'#10231d','#2e473d',15))
    out+= [t(92,217,'Motif inventory',23,700,ink),t(92,244,'Six candidate modules with reusable axial ports',15,400,muted)]
    names=['Fork','Cross-tie','Z relay','Wedge','Partial','Chain']
    for i,(k,g) in enumerate(MOTIFS.items()):
        x=165+(i%3)*190;y=302+(i//3)*360
        out.append(t(x,y-15,k+' / '+names[i],17,700,accent,'middle'))
        out.append(block(g,x,y+25,45,ink))
        out.append(t(x,y+223,f'{g.h:g}U axis',13,400,muted,'middle'))
    out.append(rect(692,180,742,852,'#10231d','#2e473d',15))
    out+= [t(718,217,'Inscription compositions',23,700,ink),t(718,244,'B tests shared anchors aligned to a regular node grid.',15,400,muted)]
    examples=[('A / Alternating', [['F1','F3'],['F4','F2']]),('B / Interlocked',[['I1'],['F5','F3']]),('C / Asymmetric',[['F5','F1'],['F6','F3']])]
    # Scale all columns identically to compare physical rhythm and length.
    for i,(label,seq) in enumerate(examples):
        x=826+i*240;y=302; u=42
        out.append(t(x,y-15,label,17,700,accent,'middle'))
        s,end=specimen(seq,x,y+8,u,ink)
        assert y+8+end < 1020, (label,end)
        out.append(s)
    out+= [t(67,1081,'All strokes are clean vectors. F1–F6 and I1 (grid-aligned shared-anchor cluster) are experimental IDs, not phonetic or semantic assignments.',17,400,muted),
           t(67,1110,'Primary / secondary diameter ratio 1 : 0.55. Shared axial ports connect visually; intentionally detached features remain separate.',15,400,muted)]
    return ''.join(out)+'</svg>'

def stroke_study():
    w,h=1500,840
    out=[svg_begin(w,h,'Necrotek comparative stroke study','Identical original geometry drawn with three different stroke weight ratios.'),rect(0,0,w,h,'#f4f6f1')]
    out+=[t(68,65,'NECROTEK / NWS-0.1',18,700,'#34654e'),t(68,116,'Stroke comparison',47,700),t(70,152,'Identical I1 shared-anchor geometry • compare visual clarity, node apertures and connection weight',18,400,'#52635a')]
    for i,(stroke,label,detail) in enumerate([(.10,'0.10 U','Light'),(.13,'0.13 U','Atlas candidate'),(.18,'0.18 U','Specification starting point')]):
        x=69+i*468; y=195
        out.append(rect(x,y,438,555,'#ffffff','#ccd7ce',14))
        out.append(t(x+20,y+42,label,30,700))
        out.append(t(x+20,y+70,detail,17,400,'#52635a'))
        out.append(block(INTERLOCKED['I1'],x+219,y+100,52,stroke=stroke))
        out.append(line(x+22,y+450,x+416,y+450,'#ccd7ce'))
        out.append(t(x+21,y+482,'Reduced-scale specimen',15,400,'#52635a'))
        out.append(block(INTERLOCKED['I1'],x+332,y+463,13,stroke=stroke))
    out.append(t(70,802,'U = primary node diameter. These are display comparisons, not guaranteed manufacturing or legibility thresholds.',16,400,'#52635a'))
    return ''.join(out)+'</svg>'

def alignment_study():
    w,h=1120,790
    out=[svg_begin(w,h,'Necrotek I1 node alignment revision','Side-by-side comparison of the irregular original and a grid-aligned asymmetric compound with the same connection graph.'),
         rect(0,0,w,h,'#0b1513')]
    ink='#d5f8db';muted='#91ae9b';accent='#72cd91'
    out+=[t(58,58,'NECROTEK / NWS-0.1',18,700,accent),t(58,108,'I1 node alignment',43,700,ink),
          t(58,143,'Asymmetric topology retained; consistent left/right lanes and axial row spacing.',17,400,muted)]
    for i,(label,subtitle,g) in enumerate([('I1 / R0','Original irregular arrangement',interlocked_original()),('I1 / R1','Revised grid-aligned arrangement',interlocked())]):
        x=58+i*512;y=180
        out.append(rect(x,y,492,551,'#10231d','#2e473d',14))
        out.append(t(x+24,y+41,label,26,700,ink))
        out.append(t(x+24,y+72,subtitle,16,400,muted))
        # The dashed grid is non-glyph annotation and deliberately highlights alignment.
        cx=x+246; gy=y+108; scale=61
        for lane in [-1.35,0,1.35]:
            out.append(line(cx+scale*lane,gy-16,cx+scale*lane,gy+scale*6.42,'#39624b',1,'5 5'))
        for row in range(6):
            ry=gy+scale*(.75+row*1.025)
            out.append(line(cx-125,ry,cx+125,ry,'#39624b',1,'5 5'))
        out.append(block(g,cx,gy,scale,ink))
        out.append(t(x+246,y+529,'Irregular lateral offsets' if i==0 else 'Fixed lanes x = ±1.35U • row pitch 1.025U',14,400,accent,'middle'))
    out.append(t(58,765,'The dashed grid is a construction guide, not part of the glyph. Branch occupancy and topology remain asymmetric.',14,400,muted))
    return ''.join(out)+'</svg>'

def validate_alignment(g):
    original=interlocked_original()
    if set(g.edges)!=set(original.edges):
        raise ValueError('Revision must preserve the original asymmetric connection graph')
    for name,(x,y,r) in g.nodes.items():
        if r==0: continue
        expected_x=-1.35 if name.startswith('l') else 1.35 if name.startswith('r') else 0
        row=(y-.75)/1.025
        if abs(x-expected_x)>1e-8 or abs(row-round(row))>1e-8:
            raise ValueError(f'I1 node {name} is off the regular grid')
    print('I1: fixed lane, row and asymmetric connection topology verified')

def validate(g, name, stroke=.13):
    circles=[p[1:] for p in g.geometry() if p[0]=='circle']
    lines=[p[1:] for p in g.geometry() if p[0]=='line']
    for i,(x,y,r) in enumerate(circles):
        for a,b,rr in circles[i+1:]:
            gap=hypot(x-a,y-b)-r-rr-stroke
            if gap < .12-1e-8:
                raise ValueError(f"{name}: circle clearance {gap:.3f}U")
    for x,y,r in circles:
        for a,b,c,d in lines:
            dx,dy=c-a,d-b
            f=max(0,min(1,((x-a)*dx+(y-b)*dy)/(dx*dx+dy*dy)))
            dist=hypot(x-(a+f*dx),y-(b+f*dy))
            tangent_end=abs(hypot(x-a,y-b)-r)<1e-7 or abs(hypot(x-c,y-d)-r)<1e-7
            if dist<r-1e-7 or (not tangent_end and dist-r-stroke < .12-1e-8):
                raise ValueError(f"{name}: line crosses or approaches nonconnected circle at {(x,y)}: {dist-r-stroke:.3f}U")
    # An interior/interior crossing is forbidden unless modeled as a node or an
    # explicit break. Intersections at endpoints are explicit T/port joints.
    for i,(a,b,c,d) in enumerate(lines):
        dx,dy=c-a,d-b
        for e,f,k,l in lines[i+1:]:
            ex,ey=k-e,l-f
            den=dx*ey-dy*ex
            if abs(den)<1e-9: continue
            t=((e-a)*ey-(f-b)*ex)/den
            u=((e-a)*dy-(f-b)*dx)/den
            if 1e-6<t<1-1e-6 and 1e-6<u<1-1e-6:
                raise ValueError(f"{name}: unclassified interior intersection")
    return len(circles),len(lines)

if __name__=='__main__':
    # Validate every geometry and artifact before writing.
    from xml.etree import ElementTree as ET
    for k,g in (MOTIFS | INTERLOCKED).items():
        assert g.nodes['in'][0:2] == (0,0)
        end='exit' if 'exit' in g.nodes else 'out'
        assert g.nodes[end][0:2] == (0,g.h)
        print(k, "validated circles / straight segments",validate(g,k))
    validate_alignment(INTERLOCKED['I1'])
    for filename,data in [('primitive-atlas.svg',atlas()),('compound-studies.svg',studies()),('stroke-study.svg',stroke_study()),('i1-alignment-revision.svg',alignment_study())]:
        ET.fromstring(data)
        (OUT/filename).write_text(data+'\n',encoding='utf-8')
        print(filename,len(data),'characters')
