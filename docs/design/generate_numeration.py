"""NABNS-0.1 numeric design laboratory. Original geometry; no third-party packages."""
from pathlib import Path
from xml.etree import ElementTree as ET
from generate_design import Glyph, validate, svg_begin, block, rect, t, line

OUT = Path(__file__).resolve().parent
WIDTHS = (8, 16, 32, 64)
PITCH = .85
FIRST = .95
LANE = 1.35
RADIUS = .275
RISE = .22
STROKE = .13
TICK = .35
GROUP_TICK = .80
TOP_HALF = .72
TOP_RISE = .42
BOTTOM_RADIUS = .50
BOTTOM_GAP = 1.00
STYLES = ('straight', 'angular', 'notch')

def width_for(value):
    if type(value) is not int or value < 0:
        raise ValueError('Expected nonnegative integer')
    for width in WIDTHS:
        if value < (1 << width):
            return width
    raise ValueError('Magnitude exceeds 64 bits')

def row(width, bit):
    return FIRST + (width - 1 - bit) * PITCH

def geometry(value, style='angular', groups=True):
    width = width_for(value)
    if style not in STYLES:
        raise ValueError('Unknown marker variant')
    g = Glyph(row(width, 0) + BOTTOM_GAP + BOTTOM_RADIUS)
    g.node('top', 0, 0)
    g.line(-TOP_HALF, -TOP_RISE, 0, 0)
    g.line(TOP_HALF, -TOP_RISE, 0, 0)
    previous = 'top'
    for bit in reversed(range(width)):
        y = row(width, bit)
        slot = f'slot{bit}'
        g.node(slot, 0, y).edge(previous, slot)
        g.line(0, y, -TICK, y)
        previous = slot
        if value & (1 << bit):
            if style == 'notch':
                g.line(0, y, LANE, y)
            else:
                marker = f'marker{bit}'
                g.node(marker, LANE, y - (RISE if style == 'angular' else 0), RADIUS)
                g.edge(slot, marker)
        # Between this bit and the next lower one, mark the boundary
        # after every group of three counted upward from the lowest bit.
        if groups and bit and bit % 3 == 0:
            boundary = f'group{bit}'
            gy = y + PITCH / 2
            g.node(boundary, 0, gy).edge(previous, boundary)
            g.line(0, gy, -GROUP_TICK, gy)
            previous = boundary
    g.node('bottom', 0, row(width, 0) + BOTTOM_GAP, BOTTOM_RADIUS)
    g.edge(previous, 'bottom')
    return g

def decode_centers(g):
    """Round trip from observed node coordinates in the angular prototype,
    independent of named nodes and the input value. Not an image/OCR decoder."""
    circles = [p[1:] for p in g.geometry() if p[0] == 'circle']
    bases = [(x,y,r) for x,y,r in circles if abs(x) < 1e-9 and abs(r-BOTTOM_RADIUS) < 1e-9]
    if len(bases) != 1:
        raise ValueError('Expected one terminal ring')
    bottom = bases[0][1]
    raw = 1 + (bottom - BOTTOM_GAP - FIRST) / PITCH
    width = round(raw)
    if width not in WIDTHS or abs(raw-width) > 1e-8:
        raise ValueError('Invalid field length')
    bits = set()
    for x,y,r in circles:
        if abs(x) < 1e-9:
            continue
        raw = width - 1 - (y + RISE - FIRST) / PITCH
        bit = round(raw)
        if (abs(x-LANE) > 1e-8 or abs(r-RADIUS) > 1e-8 or
            abs(raw-bit) > 1e-8 or bit not in range(width) or bit in bits):
            raise ValueError('Invalid marker lane, slot or shape')
        bits.add(bit)
    value = sum(1 << bit for bit in bits)
    if width_for(value) != width:
        raise ValueError('Noncanonical width')
    return value

def check():
    values = list(range(256)) + [256,257,65535,65536,2**32-1,2**32,2**64-1]
    for value in values:
        for groups in (False, True):
            g = geometry(value, groups=groups)
            assert decode_centers(g) == value
            # The all-ones forms contain every possible marker adjacency.
            validate(g, str(value), STROKE)
            for i in range(width_for(value)):
                assert g.nodes[f'slot{i}'] == (0,row(width_for(value),i),0)
                assert (f'marker{i}' in g.nodes) == bool(value & (1 << i))
            expected_groups = (width_for(value)-1)//3 if groups else 0
            assert sum(n.startswith('group') for n in g.nodes) == expected_groups
    for style in STYLES:
        validate(geometry(255,style),style,STROKE)
    for bad in (-1, 2**64, 1.5, True):
        try:
            width_for(bad)
        except ValueError:
            pass
        else:
            raise AssertionError('Accepted invalid or oversized magnitude')
    print(f'{len(values)*2} coordinate round trips; variant geometry and invalid magnitudes passed')

INK='#d5f8db'; MUTED='#91ae9b'; ACCENT='#72cd91'; BG='#0b1513'; CARD='#10231d'; BORDER='#2e473d'
def heading(w,h,title,subtitle):
    return [svg_begin(w,h,title,subtitle),rect(0,0,w,h,BG),
        t(54,53,'NECROTEK / NABNS-0.1',17,700,ACCENT),
        t(54,99,title,43,700,INK),t(56,132,subtitle,17,400,MUTED)]

def variants():
    w,h=1130,720
    out = heading(w,h,'Numeral construction studies','Same magnitude (20), identical bit slots and frame; three active-marker candidates.')
    names = [('straight','A / Straight ring','Direct lateral connection'),
             ('angular','B / Angular ring','Recommended: inclined link, fixed node lane'),
             ('notch','C / Extended notch','Most compact, least distinct from indexing')]
    for i,(style,label,sub) in enumerate(names):
        x=54+i*344; y=165; cw=330
        out += [rect(x,y,cw,492,CARD,ACCENT if style=='angular' else BORDER,14),
                t(x+18,y+37,label,23,700,INK),t(x+18,y+63,sub,13,400,MUTED)]
        cx=x+cw/2; gy=y+110; u=40
        out += [line(cx+LANE*u,gy-24,cx+LANE*u,gy+7.2*u,'#39624b',1,'5 5'),
                block(geometry(20,style),cx,gy,u,INK),
                t(cx,y+471,'00010100  =  20',18,700,ACCENT,'middle')]
    out += [t(54,694,'Dashed alignment guides are annotations. The left slot notches are structural, not value bits.',15,400,MUTED)]
    return ''.join(out)+'</svg>'

def chart():
    w,h=1400,1050
    out = heading(w,h,'Axial binary numerals','One value, one framed spine. Active markers carry powers of two; indexing is invariant.')
    # 7 specimens at the same size; 16-bit glyph at the same unit scale.
    out += [rect(54,166,1002,324,CARD,BORDER,14),
            t(74,200,'8-bit magnitudes',22,700,INK)]
    for i,value in enumerate([0,1,5,8,20,42,255]):
        cx=128+i*141
        out += [t(cx,232,str(value),24,700,INK,'middle'),
                block(geometry(value),cx,255,23,INK),
                t(cx,466,format(value,'08b'),15,400,ACCENT,'middle')]
    out += [rect(1073,166,273,813,CARD,BORDER,14),
            t(1094,200,'16-bit expansion',22,700,INK),
            t(1208,232,'256',24,700,INK,'middle'),
            block(geometry(256),1208,255,23,INK),
            t(1208,641,'00000001',16,400,ACCENT,'middle'),
            t(1208,661,'00000000',16,400,ACCENT,'middle'),
            t(1094,730,'Same pitch and marker lane.',14,400,MUTED),
            t(1094,752,'One active marker (bit 8).',14,400,MUTED)]
    # Anatomy: 20 with true geometric positions and annotations, no guides in glyph.
    out += [rect(54,506,1002,473,CARD,BORDER,14),
            t(74,541,'Reading the value 20',22,700,INK)]
    cx=480; gy=586; u=39
    out += [block(geometry(20),cx,gy,u,INK)]
    for bit in reversed(range(8)):
        y=gy+row(8,bit)*u
        active = bit in (2,4)
        out += [t(cx-90,y+4,str(1<<bit),15,700 if active else 400,ACCENT if active else MUTED,'end'),
                t(cx-56,y+4,f'b{bit}',12,400,MUTED,'end')]
        if active:
            ny=y-RISE*u
            out += [line(cx+(LANE+RADIUS+.10)*u,ny,cx+155,ny,ACCENT,1),
                    t(cx+166,ny+5,f'+ {1<<bit}',17,700,ACCENT)]
    out += [t(94,585,'Bit weight',15,700,ACCENT),
            t(94,609,'Highest at top',14,400,MUTED),
            t(94,631,'Lowest at bottom',14,400,MUTED),
            t(702,578,'Open angular header',17,700,INK),
            t(702,601,'Numeric class + orientation',14,400,MUTED),
            line(cx+TOP_HALF*u+8,gy-TOP_RISE*u,690,gy-TOP_RISE*u,MUTED,1),
            t(702,750,'Value = 16 + 4 = 20',21,700,ACCENT),
            t(702,781,'Left: index every slot.',15,400,MUTED),
            t(702,804,'Long left ticks: groups of three.',15,400,MUTED),
            t(702,827,'Right: active bits only.',15,400,MUTED),
            t(702,912,'Closed axial footer',17,700,INK),
            t(702,935,'Fixed orientation and field length',14,400,MUTED)]
    bottom_y=gy+(row(8,0)+BOTTOM_GAP)*u
    out += [line(cx+(BOTTOM_RADIUS+.10)*u,bottom_y,690,bottom_y,MUTED,1),
            t(54,1018,'Original provisional geometry  •  U = primary node diameter  •  pitch 0.85U  •  stroke 0.13U  •  no semantic reliance on color',15,400,MUTED)]
    return ''.join(out)+'</svg>'

if __name__ == '__main__':
    check()
    for filename,content in [('numeral-marker-study.svg',variants()),('numeral-reference-chart.svg',chart())]:
        ET.fromstring(content)
        (OUT/filename).write_text(content+'\n',encoding='utf-8')
        print('Wrote',filename)
