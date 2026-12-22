# NAMNS — Connected quadrant operator grammar (A3 / B3)

**Status:** Working arithmetic architecture approved by EXIOUS (2026-12-20). The bare link and four-quarter cradle topology, with parallel circuit/orbital rendering profiles, advance as the working design. Individual non-addition mask assignments and numerical metadata remain provisional. This revises [A2/B2 mathematical notation](MATHEMATICAL_NOTATION.md); no live application changes. All artworks are original, not transcriptions of official Warhammer assets.

## Design intent

The mathematical operator is now the **topology of the outer cradle itself**, not an independent set of attached marks. A mathematical expression is a connected axial chain of complete numerical fields. Its linking spine is continuous *between* closed magnitude frames, terminating at their boundaries without crossing the internal payload. This is a reserved connection specifically between numeric fields; ordinary text-to-text connections are unaffected.

Each subsequent numeric field carries an incoming operation. A bare axial connection with **no outer cradle** is the addition operator. Two adjacent but disconnected numerals are separate values, not addition. The initial operand has no incoming connection and no arithmetic cradle. A detached standalone magnitude with an outer arithmetic cradle is not valid under this profile.

[Link versus adjacency](quadrant-link-distinction.svg) · [Operator atlas](quadrant-operator-atlas.svg) · [All 16 masks](quadrant-mask-atlas.svg) · [Connected expressions](quadrant-equations.svg)

## Occupancy grammar

Four quarter-segments are independently absent or present: upper-left (UL), upper-right (UR), lower-left (LL), lower-right (LR). This produces 16 masks, including the zero state. Segments contain no ticks, terminal nodes, forks, or additional operator decorations. They connect to the central link at their respective top/bottom apex, not to information-bearing interior features. A3 and B3 use identical masks; their contour shapes differ as rendering profiles.

**Basic arithmetic uses only the two upper quadrants**, keeping frequent operations maximally simple. The exact allocation below is a design proposal (addition by a bare link follows EXIOUS's explicit suggestion; other assignments are candidates).

| Operation | UL | UR | LL | LR | Mask | Visual cue |
| --- | --- | --- | --- | --- | --- | --- |
| Addition | 0 | 0 | 0 | 0 | 0000 | Plain centerline link |
| Subtraction | 1 | 0 | 0 | 0 | 1000 | Upper-left quarter |
| Division | 0 | 1 | 0 | 0 | 0100 | Upper-right quarter |
| Multiplication | 1 | 1 | 0 | 0 | 1100 | Upper half-cradle |
| Power | 0 | 0 | 1 | 0 | 0010 | Lower-left quarter |
| Root | 0 | 0 | 0 | 1 | 0001 | Lower-right quarter |
| Equality | 0 | 0 | 1 | 1 | 0011 | Lower half-cradle, visually closing the relation |
| Less than | 1 | 0 | 1 | 0 | 1010 | Left half-cradle |
| Greater than | 0 | 1 | 0 | 1 | 0101 | Right half-cradle |

The seven unused masks (0110, 0111, 1001, 1011, 1101, 1110, 1111) are reserved. Do not infer their meanings. The initial exact-operand semantics and precedence proposal from A2/B2 remain available for future parser work. Equality is a relational assertion, not assignment or a guaranteed evaluated result; a chained expression is read from the first operand through the subsequent incoming operators, with explicit grouping and precedence rules applied. For example 2^8=256 places power on 8 and equality on 256.

The lower segments belong to the **same enclosed field** as its upper segments, not the next field. This distinguishes a lower-operator segment from an upper segment of an adjacent operator-bearing operand. When the final field has a lower segment, a short terminal axial tail joins that segment's apex to the magnitude border. A final field without lower segments has no terminal operator tail.

## Geometry

- Keep A2/B2 internal base-256 encoding, top orientation key, symmetric diagonal circuit chamfers, signed literal footer marks and cell pitches. Those data/identity keys are not operator decorations.
- A3 outer quarter: begin at axial apex (0, −0.45U); travel horizontally to x = ±1.72U, then diagonally to (±2.15U, −0.02U), then vertically to y = 1.40U; mirror for the lower quarters.
- B3 outer quarter: radius 2.15U centered at (0, 1.70U) relative to top (or corresponding last-cell center for lower). Begin at top apex (0, −0.45U) and terminate 8° short of equator. Use mirrored geometry left/right and upper/lower. Full upper/lower and left/right combinations are not closed rings; small side gaps preserve segment identities.
- 0.13U shared stroke. Frame-to-frame centerline separation is 1.25U along the connected column. The resulting centerline distance between facing upper/lower apices is 0.35U (0.22U clear accounting for two rounded stroke outlines, excluding the deliberate spine connection).
- A3 equator gap is 0.60U centerline; B3 equator gap is about 0.598U centerline. The clear gap is about 0.47U at the tested stroke. Lateral extent including stroke remains inside the 6U nominal writing envelope.
- A multi-cell field uses its first and last cell as the reference positions for upper and lower quarters; it receives one operator mask for the whole magnitude. Longer values are never split into separate arithmetic terms.

## Other mathematical channels and compatibility

The A2/B2 operator and postfix codes are not silently reused. In A3/B3 the **entire outer cradle band, both upper and lower, belongs to arithmetic**. Thus the old lower cradle for units/checksum would be ambiguous and is disabled in this candidate. Units, magnitude checks and additional metadata remain planned, but need a distinct channel, e.g. a separately typed auxiliary frame off the main axis or an explicit metadata block. Do not add extra ticks to arithmetic cradles merely to recover this older feature. Literal negative signs remain separate inside the magnitude border. Fractions, grouped expressions, and the wide two-column register still need updated rendering/scope tests with the connected-axis grammar. The prototype renders only an explicitly supplied sequence of linked integers; no free-form mathematical parser, automatic evaluation, unit grammar, or OCR has been built.

## Reproduction and validation

Run `python3 generate_quadrant_operators.py` in this directory. It generates original SVG sheets; checks all 16 occupancy signatures for each of two styles, recovers masks from the exact generated SVG primitive elements (not from the original mask), parses 128 rendered mask/value cases and 72 linked chains with every defined incoming operator and representative signed or multi-cell operands, rejects ambiguous initial/incoming operator cases, checks key axial/side clearances analytically, and verifies the representative arithmetic examples. Sheets were rasterized and visually inspected. This is not an independent image-reading or manufacturing validation, a general collision checker, or a claim of canonical Necron math.

**Decision:** The bare link and four-segment topology are accepted as the working arithmetic architecture; A3/B3 remain paired profiles. Review exact remaining masks, scope geometry and distinct numerical metadata before integration. The seven unused masks remain reserved.
