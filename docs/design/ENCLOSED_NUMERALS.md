# NAMNS — Enclosed numeral architecture studies

**Status:** Exploratory visual comparison following EXIOUS's suggestion of enclosed numerical glyphs. This document does not change the binary or open axial multistate profiles or the live renderer. All geometries are original.

## Research basis

- Kirk Miller, [Background for Unicode consideration of Cistercian numerals](https://www.unicode.org/L2/L2020/20290-cistercian-digits.pdf), 2020, and [MathWorld: Cistercian numerals](https://mathworld.wolfram.com/CistercianNumerals.html). Historical Cistercian forms encode decimal place values in separate regions of a shared stave, forming one symbol for 1–9999. Regional variations illustrate why orientation and placement conventions must be explicit. The basic system has no standalone zero numeral. We use the abstract positional-compounding principle rather than importing historical glyph shapes.
- Marín Silva, Strand and Miller, [Unicode request for Kaktovik numerals](https://www.unicode.org/L2/L2021/21058r-kaktovik-numerals.pdf), 2021. This living Iñupiaq-designed base-20 numeral system has a sub-base of five expressed by a compositional shape structure that supports visual arithmetic. The design lesson is constrained reusable shapes, not the use of its actual numerals.
- Freitas and Shell-Gellasch, [The Mayan number system](https://old.maa.org/press/periodicals/convergence/when-a-number-system-loses-uniqueness-the-case-of-the-maya-the-mayan-number-system), Mathematical Association of America. Vertical higher-to-lower places and reusable units illustrate economical vocabulary and separate positional structure. The modified calendar radix is not the same as the commodity notation; the lesson is to declare the radix and context.
- GS1, [2D Barcodes at Retail Point-of-Sale Implementation Guideline](https://ref.gs1.org/guidelines/2d-in-retail/1.1.0/). Finder patterns, orientation features, and a clear surrounding margin support recognition independently of data. Necrotek can reserve a stable frame and a clear zone, without looking or functioning as a barcode. Machine scanning and error correction have not been implemented.

These sources support design principles, not a claim that Necrons canonically use a particular base or numeration grammar.

## Common candidate grammar

One frame signifies a complete number. It is separate from the surrounding open, axial writing glyphs. The enclosed digits are base 256; each is composed of four independently encoded base-4 states. Weights, viewed upright, are upper-left 64, upper-right 16, lower-left 4, lower-right 1. The highest base-256 place is above the lowest. A zero value is one intact frame and invariant datum, with state 0 in each port; leading zeros are omitted. Unsigned 64-bit magnitudes only in this experimental generator.

The shape of the outer frame remains recognizable regardless of magnitude. The rectilinear candidates have a clipped upper-left corner; the circular candidate has a short inward top notch. These key orientation. Numeric frames remain disconnected from the text spine; a proposed clear margin is to be tested against nearby orthographic and major glyphs. The prior opposition to generic cages still applies to ordinary text: enclosure has the distinct role of numerical class marker.

Alternate families are design candidates, not interchangeable glyphs within an untagged inscription. An eventual profile must declare the approved family and radix. Signs, fractions, units, identifiers and message validation may be designed after selecting the core geometry.

## Candidate families

[Equal-value visual comparison](enclosed-numeral-comparison.svg) · [Four-state visual key](enclosed-numeral-states.svg)

| Family | State 0 | State 1 | State 2 | State 3 | Invariant datum |
| --- | --- | --- | --- | --- | --- |
| A — Circuit panel | Absent | Elbow | Stepped trace ending in ring | Orthogonal split trace | Square junction on shared spine |
| B — Orbital capsule | Absent | Inner arc | Outer arc | Both arcs | Central diamond |
| C — Perimeter register | Absent | Upper tick | Lower tick | Both ticks | Central short horizontal datum |
| D — Dual-rail circuit | Gap | Continuous bridge | Ring in line | Offset bypass | Central short horizontal datum |

A emphasizes rooted, connected structures and visually distinct states. B implements the proposed crescent idea using two invariant radial lanes, rather than arbitrary arc displacement. Its single-cell circle extends into a capsule of unchanged width when additional places are required. C puts all payload on the frame walls: this is compact but may resemble a tally or ruler, and decoding depends strongly on knowing the individual row positions. D models the data as rail connectivity instead of branches; it has a manufacturing/circuit aesthetic but interrupted rails may be slower for a person to decode. Whether any family is readable at small scale remains untested.

## Geometry and density

All frames use 3.40U centerline width, so occupied width including 0.13U stroke is 3.53U, well inside the draft NWS envelope of ±3U. First cell centers are 1.70U from top, and frame ends extend 1.70U past the last center. A single-cell frame thus occupies 3.53U axial height including stroke. Multi-cell pitch is family dependent. All features use fixed lanes, row offsets or angular sectors. Arc dimensions are not semantic beyond the declared band identity.

| Family | Pitch | Height for 2 cells | Height for 8 cells |
| --- | ---: | ---: | ---: |
| A | 2.45U | 5.98U | 20.68U |
| B | 2.60U | 6.13U | 21.73U |
| C | 2.05U | 5.58U | 17.88U |
| D | 2.35U | 5.88U | 19.98U |

For comparison, the open NAMNS base-256 design occupied 17.80U for eight cells, and the initial 64-bit NABNS frame occupied 56.55U. Enclosing the field sacrifices some space in exchange for recognition. C is nearly as short as open NAMNS; the other families are approximately 12–22% taller. This is axial-length comparison, not a physical-area or measured readability comparison.

## Reproduction and validation

Run `python3 generate_enclosed.py` in this directory. Original SVGs are generated using standard-library Python and the existing atlas helpers. All 256 single-cell shapes per family have distinct sorted primitive signatures within that family (1,024 configurations). The program checks each port's four generated state signatures and verifies recomposition of all 256 single-cell values plus seven wider boundary cases for each family (1,052 generated-value checks). It parses the generated SVG and the sheets were rasterized and visually reviewed.

These are generator-level shape-signature and arithmetic checks, not independent recognition tests on raster images. They do not certify arbitrary SVG inputs, manufacturing, full path clearance, crossings, rotation recovery, orthographic collisions or empirical readability. The four profiles are exploratory and no final numeral shape has been selected.

## Recommendation and next gate

Keep A and B as leading candidates, because A has strong distinction from the circle-heavy linguistic layer while B offers a distinctive enclosed arc aesthetic. C is the density benchmark; D is an alternative topology. Compare them at several physical sizes next, including zero, maximum occupancy, mixed states, and similar pairs with a single changed state, both alone and embedded between original linguistic compounds. Confirm class recognition first, then exact magnitude reading. Only after this should one family become the default.
