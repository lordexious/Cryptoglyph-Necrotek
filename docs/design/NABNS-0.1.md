# NABNS-0.1 — Numerical glyph prototype

**Status:** Milestone C, candidate for visual approval. This is an original project design, not a canonical Necron numbering system. It retains section 8 of the [NWS working specification](https://github.com/lordexious/Cryptoglyph-Necrotek/blob/review/nws-0.1-spec/docs/NECROTEK_WRITING_SYSTEM_SPEC.md).

## Design intent

Numerals should communicate an exact machine-readable magnitude while remaining recognizable as inscriptions. A single framed axis carries a complete nonnegative integer. The invariant indexing channel identifies positions; the data channel carries only active bits. This reflects the design philosophy of disciplined, mechanized communication without adding decoration or requiring mirrored geometry. Neither base two nor this particular topology is established as official lore.

## Candidate marker comparison

[View the three original marker studies](numeral-marker-study.svg).

- **A — Straight ring:** attached secondary ring on a regular lateral lane; simplest geometric correspondence.
- **B — Angular ring (recommended):** slightly inclined branch from a slot to a secondary ring. Every side node occupies the same vertical lane and has the same vertical offset from its slot.
- **C — Extended notch:** smaller envelope and fewer primitives, but an active bit is less visually distinct from the indexing notches.

B is the default candidate in the [numeral reference chart](numeral-reference-chart.svg). This recommendation is not a final approval.

## Encoding and visual grammar

- Unsigned nonnegative integer. Choose the shortest sufficient field from 8, 16, 32 or 64 bits. Reject values outside 0–2⁶⁴−1 and unsupported numeric formats.
- Read the field bottom-to-top: the lowest data slot is bit 0, then bit 1, etc. The total is the sum of 2 raised to each active bit index.
- Short left notches index every slot. They carry no binary value. An absent right-hand marker is a zero; a present right-hand active marker is a one.
- A longer left notch *between* slots marks optional grouping boundaries after each third bit counted from the bottom. It is not a slot. Incomplete high-order groups are legal.
- The open angular header and closed axial footer are different. The full framing and indexing establish orientation and field length. The delimiter pair is proposed for the numeric class, pending collision checks against text and concept glyphs.
- Leading zero slots are retained. Zero uses the same eight-bit frame and indexing structure with no right-hand markers.
- A boundary is not a text connection port. A complete number remains intact until a separately specified continuation convention exists.

## Exact provisional geometry

U is the diameter of the primary circular node, y increases downward. The top header's apex is (0, 0). For width w and bit i, slot center y = 0.95U + (w−1−i) × 0.85U.

| Component | Candidate B |
| --- | --- |
| Common stroke | 0.13U |
| Slot pitch | 0.85U |
| Short index notch endpoint | x = −0.35U, same slot y |
| Optional group notch | x = −0.80U, halfway between adjacent slots |
| Active branch | Slot (0, y) to perimeter of a secondary ring centered (1.35U, y−0.22U) |
| Secondary ring diameter | 0.55U |
| Header | Two straight lines from (±0.72U, −0.42U) to (0, 0) |
| Footer center | x = 0, y = lowest slot y + 1.00U |
| Footer diameter | 1.00U |

All numeric markers use a declared lane and fixed offset, not individually placed side nodes. B's adjacent ring outline clearance is 0.17U at the proposed stroke; the long index mark is separated from each adjacent row by 0.425U centerline distance. Color and stroke thickness encode nothing.

The eight-bit candidate is approximately 8.95U in height including stroke caps; at 16, 32, and 64 bits the same pitch results in approximately 15.75U, 29.35U, and 56.55U respectively. This is deliberate for the first one-spine layout, not a claim of optimal information density for long numbers. A denser grouped or multiple-spine extension may be worth exploring after completing the primitive tests.

## Validation and reproduction

Run `python3 generate_numeration.py` from this directory. The standard-library generator uses the design atlas's geometry helper. It tests all 256 eight-bit magnitudes and seven wider or boundary values, with optional grouping both disabled and enabled (526 coordinate round trips). It verifies lane positions and bit/slot membership, canonical field widths, expected group counts, tested circle clearances and straight-segment crossing constraints. It also rejects representative invalid or overflowing values and checks three complete-marker candidate geometries. The SVGs were parsed and rasterized for visual inspection.

The decoder reconstructs magnitude from in-memory geometric circle centers in candidate B; it is not a vision/OCR decoder, does not validate arbitrary malformed drawings, and is not a full inscription parser. Geometry checking is not exhaustive manufacturing clearance certification. Signed/fractional values, multiline/multispine forms, checksum, and full text class collision checks remain future work. No legacy renderer or published application changes are included.

## Review gate

Approve or revise the active-bit marker, class delimiter pair, explicit indexing marks, group marks and proportions. Then implement numeral support alongside—not in place of—the legacy profile.
