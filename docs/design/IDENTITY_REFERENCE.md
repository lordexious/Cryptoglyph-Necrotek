# Necrotek axial semantic grammar — Study 03: identity and reference

**Status:** candidate design, not yet a production app feature. Profile: `axial-semantic@0.1-study3`. Builds on the unary and relational studies and the general passage translation requirements. All example content is synthetic.

## 1. Purpose

The existing single-ring entity roots identify categories (construct, individual, system, etc.), not specific discourse participants. In a passage with several members of one category, repeating their category cannot identify who did what. Introduce a typed local reference once, then use that reference in later clauses. References are machine-readable within the document; they are neither quantities nor global identifiers.

This follows the established principles: simple geometry, high information density, geometric alignment without obligatory symmetry, no decorative information carriers, and deterministic interpretation.

## 2. New visual class

| Class | Geometry | Function |
|---|---|---|
| Category | Single primary axial ring with existing ports | Entity kind |
| Reference | Two concentric primary rings with same ports | Document-local address |
| Numeral | Enclosed orbital or circuit cell | Numeric value |

The reference outer radius remains 0.5U; inner radius is 0.22U. With stroke 0.13U, the annular free gap is 0.15U (minimum 0.12U). Attachments terminate at the outer perimeter; the inner ring has no connections. All primary centers use the 2.05U pitch, side ring centers at x = ±1.35U, and established row pitch of 1.025U.

A single reference root has two ports, each with the existing four endpoint states:

| Code | Port state |
|---:|---|
| 0 | Absent |
| 1 | Secondary ring |
| 2 | Short notch |
| 3 | Fork |

Digit = 4 × left-state + right-state. This creates 16 distinct compact address roots; using the same primitives does not convert an address into a numerical quantity. Zero is a legal address, not null.

## 3. Extensible address fields

Addresses from 0 through 15 use a single double-ring root. Larger addresses consist of canonical most-significant-first radix-16 digits with no leading zero. The prototype supports unsigned 64-bit handles (up to 16 roots). This is an implementation bound, not a claim about fictional communication. Allocate small addresses first to minimize glyph length.

A multi-root address is grouped by one detached left scope rail. The rail is functional, not ornamental:

- x = −2.72U; first and last root centers extended by 0.75U at the endpoints.
- Inward lips of 0.25U, same stroke.
- Rail must cover at least two contiguous double-ring roots, never a single-ring root or predicate.
- Rails cannot overlap; a single reference needs no rail.
- Adjacent ungrouped double-ring roots denote separate role fields, not extra digits.
- A left rail in a mathematical expression is interpreted by that expression's grammar; a left rail here is an address grouping.

The scope convention must eventually coexist with mathematical scope in the unified document parser. This study only validates isolated semantic compounds; it does not yet define arbitrary mixed-class nesting.

## 4. Definitions and resolution

A standalone binding compound begins with a reference field, followed by one single-ring category field, without an assertion, query, or command header. A reference field may contain one or multiple roots. The missing mood cap is intentional: binding extends the document's local dictionary rather than asserting a state.

Synthetic example, shown in readable notation rather than actual glyphs:

```
DEFINE @3 : construct
DEFINE @9 : individual
ASSERT DIRECT @9 @3
COMMAND SET @3 ACTIVE
QUERY STATE @3 DORMANT
```

- An address must be defined before first use and cannot be redefined in this profile.
- An undefined address is an error, not an inferred category.
- Repeated address references resolve to the same local entry.
- Two different addresses do not by themselves assert that their referents are different physical entities.
- This prototype stores the category only. Names, identifiers supplied by the author, lexical literals, aliases, quantification, group membership, and discourse scope beyond the document require further grammar. It does not yet preserve arbitrary proper names from text.
- The downstream translator should assign references only when supported by the passage, and preserve ambiguity rather than guessing coreference.

## 5. Existing clause composition

The current command (full cap), assertion (left cap), and query (right cap) grammar is unchanged. A participant can be a single category root or a reference field. Unary clauses support the full category palette from Study 02.

The predicate remains the initial single ring. Place successive primary roots at the same pitch; do not create a new axis for a long address.

- Unary property bridge connects the predicate to the first root of the target field. A target precondition remains attached to the final target root at the following station.
- A relational shared bridge is located halfway between the last root of the first participant and the first root of the second. Role semantics and transfer's third participant remain unchanged.
- Command context remains at the head; no new mood or predicate is invented.
- Participants are counted as fields (grouped references collapse to one role), not raw roots.

This extends the semantic data model, not the ordinary numeral system. A reference address should use its own IR type (`Ref`), and must never be parsed as a count.

## 6. Design views

![Identity atlas](identity-atlas.svg)

![Definition and reuse](identity-composition.svg)

![Address scope](identity-scope.svg)

## 7. Implementation and verification

Run `python3 docs/design/generate_identity.py` from the repository root. Python 3.10+; standard library only. It generates the original SVG study plates and checks:

- Exact canonical circle/path geometry round-trip (no semantic labels or hidden data).
- Distinct compounds; 0–255, multi-root boundaries and the maximum supported address; grouped reference roles, extended unary targets, and deterministic randomized three-participant compounds.
- 8,792 previously legal category-only semantic compounds retain their exact primitive geometry.
- Generic geometric clearance plus the analytically checked concentric ring gap, aligned primary/secondary nodes.
- Document-local definition validation, invalid ranges, undefined and duplicate references.

Current run: 692 distinct reference compounds; 8,792 legacy semantic geometries unchanged. These are finite tests, not an exhaustive proof across all 64-bit addresses. Geometry decoding operates on canonical monochrome SVG groups; it is not OCR, arbitrary-image recognition, or tolerance testing of rasterized/handwritten glyphs.

## 8. App implications and next decision

Represent each document as ordered typed definitions and clauses, with reference entries resolved during validation. Keep the symbol table in structured source data to support back translation, and retain the binding compounds in rendered output to keep the category references readable from the inscription. Both orbital and circuit numeral styles remain available; identity addressing is independent of numeral style.

The double ring, radix-16 packing, bare binding head and rail treatment are candidate design decisions. They should be reviewed visually before being adopted as fixed grammar.

Next: define lexical literals/names and typed value attachments (dates, durations, units, quantity/ratio fields) so those elements and references can appear in the same semantic passage. Then solve unified document framing and test mixed rendering and reverse interpretation. No app migration is part of this study.
