# NAMNS — Mathematical notation studies (A2 / B2)

**Status:** Candidate extensions for review; not a final arithmetic standard or live application change. Based on [enclosed numerals](ENCLOSED_NUMERALS.md) and EXIOUS's proposed outer orbital cradles and diagonally opposite circuit chamfers. Artwork is original.

- [Operator atlas](math-operator-atlas.svg)
- [Complete equations](math-equations.svg)
- [Scope, sign and metadata extensions](math-extensions.svg)
- [Wide register study](math-wide-register.svg)

## 1. Separate visual channels

| Channel | Meaning |
| --- | --- |
| Closed frame | Complete magnitude field (numeric class) |
| Internal four-state ports | Base-256 place payload |
| Top key | Orientation, not data |
| Two inward footer ticks | Negative literal |
| Detached upper cradle | Incoming operation / relation |
| Detached lower cradle | Unit or optional magnitude-check metadata |
| External paired scope rails | Grouping; a divider within these rails denotes a fraction |

The numeric glyph remains disconnected from adjacent text. Its magnitude stays invariant when the operator or metadata changes. Read a column top-to-bottom. The upper cradle belongs to the operand immediately below it, and the lower cradle to the operand immediately above it. Semantic scope is explicit; equation order is not inferred from line thickness, color, arbitrary offsets or closeness alone.

### Circuit A2 frame revision

Equal upper-left and lower-right chamfers (0.30U) implement EXIOUS's request. Equal diagonal chamfers alone create 180° ambiguity. A single short inward top-center key (0.24U) preserves orientation while retaining the symmetric silhouette. The central spine begins 0.53U from either end; the key has 0.16U clear space from the spine at the proposed 0.13U stroke.

Orbital B2 retains its original top key and its circular or capsule outer frame. Both keep 3.40U centerline width and prior A/B pitches.

## 2. Cradle grammar

The orbital cradle is an outer, nearly semicircular ring (radius 2.15U, spanning 164°, centered on the first or last byte cell). The circuit cradle is an analogous open three-sided chamfered trace at x = ±2.15U and top y = −0.45U relative to the magnitude frame. The endpoints stop 0.30U short of the cell equator; an upper and lower cradle therefore remain visibly separate even on a single-cell number. Stroke is 0.13U. Both fit the existing ±3U envelope. Their minimum nominal offset at the flat top/arc is 0.45U centerline-to-centerline. Full collision certification is not yet performed.

The orbital marker sites lie at −135° and −45° on the upper cradle; circuit sites lie at x = ±0.90U along its top. A lower cradle reflects vertically, retaining left and right. Each site has four possible states: 0 absent, 1 outward notch, 2 short stem ending in hollow ring, 3 outward bifurcation. Ring radius is 0.16U; the terminal center is 0.43U outward, and fork endpoints are 0.48U outward with tangential offsets ±0.15U. Reserved combinations are not valid operators.

### Incoming operator codes

The left state identifies an operator family; the right state selects a member, so similar operations share a visual component.

| Left | Right | Meaning |
| ---: | ---: | --- |
| 1 | 1 | Add |
| 1 | 2 | Subtract |
| 1 | 3 | Unary expression negation (reserved for scoped expressions) |
| 2 | 1 | Multiply |
| 2 | 2 | Divide |
| 3 | 1 | Power |
| 3 | 2 | Root (radicand ROOT index) |
| 0 | 1 | Equal |
| 0 | 2 | Less than |
| 0 | 3 | Greater than |

A number with no incoming operation has no upper cradle. Distinguish subtraction from a negative literal. For example, the second operand of 20 − (−5) can carry a subtraction cradle and its own two inward sign ticks. Unary expression negation has a separate proposed code but attaching an operator to an entire group rather than a single operand awaits a dedicated scope convention.

Infix precedence proposal: explicit grouping first; exponentiation (right-associative); multiplication/division (left-associative); addition/subtraction (left-associative); comparison/equality last. Root applies to the preceding radicand and following index, with power-level precedence; use explicit grouping when combined with another power or root. A full parser, arbitrary chained comparisons, complex values and invalid domain handling are future tasks. The present generator places declared tokens; it does not parse natural-text equations or evaluate arbitrary expressions.

## 3. Extensions

- **Signed literal:** two inward ticks on the bottom boundary at x = ±0.28U. They are different from the single top key. A negative magnitude uses the same unsigned base-256 payload. No negative-zero encoding. Signed range is −(2⁶⁴−1) through +(2⁶⁴−1) because the sign is a distinct feature, not a two's-complement bit.
- **Fraction:** numerator field above a strictly positive denominator field, one explicit transverse divider, paired outer scope rails. These span x = ±2.68U with 0.27U inward lips; a 1.40U gap separates the two magnitude fields. This denotes an exact rational, distinct from a displayed decimal approximation. A signed numerator is supported geometrically. Normalization and equivalence are parser decisions, not inferred from drawing size. A conventional decimal can be represented as an exact fraction (e.g. 0.125 = 1/8).
- **Group:** paired scope rails without a fraction divider. Demonstrated with (2+3)×4=20. More than one level of visual scope may exceed the current envelope; nested scope and incoming group operators are reserved.
- **Power / compact magnitudes:** 3×256^12 represents 237684487542793012780631851008, larger than one 64-bit literal. It can be written using small component operands. This is mathematical notation, not a claim of evaluating arbitrary large expressions in the current generator.
- **Measurements:** one lower cradle can represent a registered unit. Reserved codes distinguish unit family from checksum. Proposed seven SI base unit code assignments, independent of incoming operator: (1,1) metre; (1,2) second; (1,3) kilogram; (2,1) ampere; (2,2) kelvin; (3,1) mole; (3,2) candela. Unit conversion and compound dimensional expressions (m/s², etc.) require a later structured dimension grammar. Incoming + and outgoing metre cradles on the same 42 field are shown in the extension atlas.
- **Magnitude validation:** lower cradle (0,r), where r = sum of all base-4 payload states modulo 4. The zero residue has a bare lower cradle; absence of a cradle means no check. This two-bit check detects any single changed quaternary state with fixed cell/port positions, but not all multiple errors or permutations, missing leading zero cells, sign, unit or operator modifications. It is noncryptographic and intentionally weak; a stronger structured checksum/CRC is a future protocol feature. A numeral may have one lower cradle in this draft. Stacking a unit and a checksum cradle would risk overlap and is not specified.

## 4. Fixed-width 16-bit register tile

An alternative to two stacked octets packs two scaled byte diagrams in one wider (not taller) frame. Left = high byte, right = low byte, with dual inward top keys to identify the two-column profile. Both bytes remain present even when one is zero. The register covers 0–65,535, not a new radix with 65,536 individually memorized glyphs. This is a fixed-width typed representation distinct from canonical variable-length narrow numbers.

| Layout | Outer width including stroke | Height (16-bit) |
| --- | ---: | ---: |
| A2 axial | 3.53U | 5.98U |
| B2 axial | 3.53U | 6.13U |
| A2/B2 tile | 5.93U | 3.53U |

The tile fits the provisional 6U envelope, shortens axial length by about 41–42%, and increases lateral width by about 68%. Its overall bounding area changes only slightly. Port artwork is scaled to 85% while maintaining the common stroke; tolerances at small size require testing. The tile is an optional register-layout experiment, not default numeration; signs, arithmetic cradles and scope around it are not yet specified.

## 5. Verification and review gate

Run `python3 generate_math_notation.py`. The generator tests 16 distinct cradle combinations in each style, uniqueness of declared operation and postfix codes, signed fields and combined prefix/postfix examples across boundary values, parses signed/annotated SVGs, fractions, wide tiles and complete sheets, verifies representative arithmetic results, and checks 3,072 single-quaternary-state mutations for the two-bit check rule. Final sheets were rasterized and visually inspected. These are programmatic shape and arithmetic checks; no general expression parser, OCR decoder, independent human readability trial, full clearance audit, physical manufacture simulation, or full algebra/dimensional grammar is implemented. No canonical Necron mathematical system is claimed.

Review A2 diagonal chamfers and orientation, operator cradle states, expression order, scope, and the independent annotation channels before adoption. The wider register and more expressive dimensional and validation extensions may remain optional technical profiles.
