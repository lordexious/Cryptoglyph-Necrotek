# NAMNS-0.1 — Axial multistate numeral studies

**Status:** Original candidate comparison for review; not approved. An alternative to [NABNS-0.1](NABNS-0.1.md), not a change to its binary grammar or the legacy renderer.

The external written system need not share a hypothetical machine's internal arithmetic representation. An advanced mechanized culture may use compact, reversible multistate structures. This is a Necrotek design choice, not established Necron canonical numeration.

## Visual grammar

[Port anatomy and four states](multistate-anatomy.svg) · [Equal-value comparison](multistate-comparison.svg)

Every digit cell has one circular primary root on the central axis. Each declared port has one of four states:

| State | Geometry |
| --- | --- |
| 0 | No active modifier at the reserved port |
| 1 | Short notch |
| 2 | Secondary terminal ring |
| 3 | Bifurcation (two open-ended branches) |

An entire numeral is one framed axial compound of one or more roots. The roots are digits of the selected radix, not decimal digits. The highest place is at the top; the lowest at the bottom. Zero is one unmodified primary root in the specified frame. Omit redundant leading zero roots. The current candidate handles unsigned integers from 0 through 2⁶⁴−1; reject invalid or overflowing values. A later extension may lift that engineering limit.

| Radix | Port weights (viewed upright) | Information per root | Tags |
| --- | --- | ---: | ---: |
| 16 | left 4, right 1 | 4 bits | 1 |
| 64 | upper-left 16, upper-right 4, lower-right 1 | 6 bits | 2 |
| 256 | upper-left 64, upper-right 16, lower-left 4, lower-right 1 | 8 bits | 3 |

A digit equals the sum of port weight × port state. Example: decimal 173 in base 256 uses state 2 at upper-left, state 2 at upper-right, state 3 at lower-left, and state 1 at lower-right. Thus 2×64 + 2×16 + 3×4 + 1 = 173. It occupies **one root** within the complete frame. It does not require individually memorizing 256 drawings.

The opening angled header and closing transverse footer show orientation; one, two or three short left notches in the header tag the radix. The notches are not data. These proposed marks need subsequent collision testing with the orthographic and semantic inventories. A document may select a numeral profile to avoid redundant per-value tags in a later grammar, but untagged mixed-radix inscriptions must not become ambiguous.

## Provisional proportions

U is the primary root diameter; positive y points downward. All measurements are centerlines except overall bounds.

- Root diameter 1.00U; stroke 0.13U; secondary ring diameter 0.55U.
- Root pitch 1.45U for base 16; 2.05U for base 64 and base 256.
- Side terminal lanes x = ±1.35U. Base 16 attaches at (±0.50U, 0) relative to root center. Multirow ports attach at (±0.40U, ±0.30U). Their terminal positions share x lanes with y offsets ±0.55U. Short notches end at x = ±0.92U. Bifurcation endpoints occupy that same terminal lane at ±0.22U from its port row.
- The header apex is (0, 0); its two ends lie at (±0.72U, −0.42U); tags appear on the left at y = 0.25U, 0.62U and 0.99U as required, ending at x = −0.35U.
- The first root is at y = 1.85U, and the footer is 1.05U beyond the last root center. Footer bar extends to x = ±0.50U. Spine connections terminate on circle perimeters.

Every side node/feature must use a declared lane and row. No visual symmetry is required. Markers are classified by topology rather than color or thickness.

## Density comparison

For the maximum unsigned 64-bit integer, the proposed geometry has the following actual outer axial height (including rounded strokes). These figures do not assume equal glyph-cell pitch across radices.

| Encoding | Number of cells/slots | Axial height | Reduction vs. binary prototype |
| --- | ---: | ---: | ---: |
| Binary (prior NABNS) | 64 | 56.55U | — |
| Base 16 | 16 | 25.20U | 55.4% |
| Base 64 | 11 | 23.95U | 57.6% |
| Base 256 | 8 | 17.80U | 68.5% |

Base 16 and base 64 are much closer in actual height than their cell counts suggest. Base 256 uses the same pitch and maximum lateral envelope as base 64, saving about 25.7% of its axial height in this test. For the value 20, base 16 uses two roots (4.90U), and base 64 and 256 each use one (3.45U). These are geometric measures, not human reading-speed tests. Width, small-scale legibility, data-entry ergonomics, and marking-process constraints are separate considerations.

## Validation

Run `python3 generate_multistate.py` in this directory. It generates and parses original SVGs and checks all 336 possible single-root states and 27 representative multi-root values, including the maximum 64-bit value in each radix (363 geometry round trips). Its coordinate decoder operates on generated root and modifier primitive geometry, not the original digit labels. It verifies fixed ring lanes, tested circle clearance, and straight-segment crossing constraints using the existing design helper. Representative malformed input types/overflow are rejected. The generated charts are also rasterized for visual review.

This does not implement OCR, arbitrary malformed-glyph recognition, full primitive collision certification or real-world engraving tolerances. The bifurcation state, frame, class tags and port weights are candidate design decisions; no text compatibility, usability or hand-decoding tests have been completed.

**Review gate:** choose a default radix or request modified port geometry. The compactness result favors base 256, while lower-port alternatives may be easier for readers. Preserve binary prototype for comparison until these decisions are made.
