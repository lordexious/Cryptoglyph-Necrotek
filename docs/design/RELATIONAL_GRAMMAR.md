# Axial semantic study 02 — Ordered multi-entity relationships

**Profile:** `axial-semantic@0.1-study2`  
**Prerequisite:** [Study 01 R1](SEMANTIC_GRAMMAR.md)  
**Status:** Proposed original construction grammar. Does not reinterpret legacy text or alter the numeric profiles. No live-renderer changes.

[Example compounds](relational-compounds.svg) · [Role order and transfer](relational-roles.svg) · [Entity category atlas](relational-entities.svg)

## Approved header revision

EXIOUS requested the command and assertion header assignments be swapped. Study 01 R1 and study 02 use the same topological header:

| Left | Right | Meaning |
| --- | --- | --- |
| Absent | Absent | Invalid |
| Present | Absent | ASSERT |
| Absent | Present | QUERY |
| Present | Present | COMMAND |

The revised mapping is not interchangeable with the earlier unreleased header assignment; a stored document must identify its profile revision. Detached row-0 context nodes retain their previous meanings, immediate (right) and authorization asserted (left), only on command compounds. The authority assertion does not prove authorization.

## Architecture: predicate and ordered participants

A predicate declares the number and order of participants it requires. Use the central spine to carry the ordered roles; do not add a universal actor, object or recipient tag to every root. A participant is a category or concept, not automatically a named or counted individual.

- Two axial primary nodes remain the study 01 R1 predicate/property construction, as previously defined.
- A three-primary-node relation has the predicate at row 1, first participant at row 3, second participant at row 5.
- Transfer needs a third participant; its fourth primary node appears at row 7. The role schema is source, recipient, transferred entity, in that order. The fourth anchor is never present merely for aesthetics.
- In study 02 the central node count and relation family together declare the supported structure. A two-participant relation cannot silently gain a third participant; a transfer cannot omit its payload.
- Role order travels with the predicate's declared schema. For example BELONG (member, group) and DIRECT (director, directed entity) use different role names but the same positional rule.
- Adjacent clauses still have an occupied-outline gap, not an implicit relation or a shared clause spine. Explicit multi-clause syntax and cross-references await review.

Repeated category glyphs do not assert identity or distinctness. Two SYSTEM roots in transfer encode the roles source and recipient; they do not establish whether those are the same or different systems. Identity/reference syntax, agent identification and pronouns must resolve this later.

## Relationship families

The predicate's horizontal side rings encode the broad two-bit family. Shared lateral anchor(s) at row 4 between the first two participant roots refine its meaning. Both participants are linked to each such anchor; the central spine remains. Zero bridge occupancy is a valid default. The reserved row 2 is empty in this prototype, not a free decorative surface.

| Predicate family | Predicate leaves | Row-4 bridge mask (left/right) | Relation | Ordered participant roles |
| --- | --- | --- | --- | --- |
| ASSOCIATION | None | 00 | ASSOCIATE | Entity, associate |
| ASSOCIATION | None | 10 | BELONG | Member, group |
| ASSOCIATION | None | 01 | LOCATE | Located entity, location |
| ASSOCIATION | None | 11 | POSSESS | Possessor, possessed entity |
| CONTROL | Left ring | 00 | DIRECT | Director, directed entity |
| CONTROL | Left ring | 10 | AUTHORIZE | Authorizing entity, authorized entity |
| COGNITION | Right ring | 00 | KNOW | Knower, known entity |
| COGNITION | Right ring | 10 | REMEMBER | Remembering entity, remembered entity |
| COGNITION | Right ring | 01 | PERCEIVE | Perceiver, perceived entity |
| EXCHANGE | Both rings | 00 | TRANSFER | Source, recipient, transferred entity |

Other family/subtype combinations are reserved. These assignments are study candidates, not canonical lore. A family code is scoped to the multi-entity construction; a two-anchor STATE/SET/OBSERVE/HOLD form retains its original semantics. The visual base remains shared, but the old predicate ports are not redefined out of context. The predicate plus count prevents ambiguous dispatch within the two studied semantic grammars; mixing with other writing profiles still requires its own class convention.

All ten relations can be asserted or queried. DIRECT, AUTHORIZE and TRANSFER can also carry command mood and optional command metadata; this expresses an instruction that the specified roles realize the relationship, not implicitly that the first participant is the issuer or that it has any rank. Query asks about a relation, assertion states it, and neither confirms external truth. Static relations are not commands in this revision; an explicit transformation predicate may be added later.

## Entity category registry

Two endpoint slots on a participant root each allow a four-state topology: absent, ring, short notch, or fork. This gives a 16-pattern space with ten categories assigned, including all four original category shapes unchanged.

| Category | Left | Right |
| --- | --- | --- |
| ENTITY | Absent | Absent |
| CONSTRUCT | Ring | Absent |
| SYSTEM | Absent | Ring |
| INSTALLATION | Ring | Ring |
| INDIVIDUAL | Notch | Absent |
| LOCATION | Absent | Notch |
| DYNASTY | Notch | Notch |
| EVENT | Ring | Notch |
| KNOWLEDGE | Notch | Ring |
| ENERGY | Fork | Absent |

The other six patterns remain unassigned. ENERGY denotes the concept, not a particular physical quantity/unit. DYNASTY is a category, not a dynasty name or rank. INDIVIDUAL does not imply overseer, person of a particular status, or a unique referent. KNOW and POSSESS are distinct relationships; the latter can express possession of knowledge but is not substituted for KNOW automatically. The new six category codes are implemented in the relational study only; a unified category registry for both clause types is a later integration step.

## Examples

- ASSERT + BELONG + CONSTRUCT + DYNASTY: “A construct belongs to a dynasty.”
- ASSERT + DIRECT + INDIVIDUAL + CONSTRUCT: “An individual directs a construct.”
- ASSERT + DIRECT + CONSTRUCT + INDIVIDUAL: “A construct directs an individual.”
- ASSERT + LOCATE + CONSTRUCT + LOCATION: “A construct exists in a location.”
- ASSERT + REMEMBER + INDIVIDUAL + EVENT: “An individual remembers an event.”
- ASSERT + POSSESS + INDIVIDUAL + KNOWLEDGE: “An individual possesses knowledge.”
- ASSERT + TRANSFER + SYSTEM + SYSTEM + ENERGY: “A system transfers energy to a system.”
- COMMAND + TRANSFER + SYSTEM + SYSTEM + ENERGY + IMMEDIATE: “Transfer energy from a system to a system immediately.”

Articles, singular/plural surface forms, tense, and identity in these glosses are not independently encoded. The study validates syntactic category and role structure, not whether the category pair is sensible, possible, or factual (a future ontology may restrict category-role combinations).

## Geometry

Use the same grid as study 01 R1: U = central primary diameter, primary station pitch 2.05U, row pitch 1.025U, lateral lanes x = ±1.35U, secondary node diameter 0.55U, uniform stroke 0.13U. The primary nodes must be at (0, y) where y is a declared odd-numbered row. A ring port ends at the ring perimeter. A short notch starts at x = ±0.50U, ends at x = ±0.98U on its participant row. A fork starts at x = ±0.50U, joins at x = ±0.90U and ends at x = ±1.35U with equal transverse offsets ±0.205U around its row; these are deliberate stroke endpoints, not misaligned node centers. No root leaf reaches into another row.

A two-participant form has axis length 6.15U from header to tail; a transfer 8.20U. Shared relation nodes and all category ring centers remain on the fixed lateral lanes. Stroke-inclusive maximum width is 3.38U. When upper detached context nodes are present, maximum occupied heights are 6.555U and 8.605U respectively, accounting for rounded stroke caps. The nominal 6U-wide text envelope remains generous. Occupied-outline gaps remain 1.8U between independent compounds. No extra enclosure or decorative frame is drawn.

## Reference implementation and tests

Run `python3 generate_semantic.py` and `python3 generate_relations.py` with Python 3.10+.

The reference enumerates 22,800 combinations over ten entity categories, ten relation types, three moods and two independent command metadata flags (using the required two- or three-participant arity). 8,600 distinct syntactically legal clauses have unique primitive signatures, exact SVG decoding and reconstruction, checked lane alignment, and the existing straight-geometry circle/segment clearance and interior-crossing validation at 0.13U. 14,200 unsupported mood/metadata combinations are rejected. Separate examples test wrong arity, retained old category shapes, and unary/multi-entity decoder separation. This is not 8,600 established words or claims about the world. The validator does not exhaustively check every nonintersecting line/line clearance, arbitrary edits/OCR, mixed-profile layout or production engraving tolerances. The reference decoder expects the isolated, canonical, untransformed geometry group.

Three original SVG sheets were rasterized and visually reviewed. No application code or numeral grammar was changed. Predicate family/subtype and new category assignments remain open to EXIOUS's review.

## Recommended next milestone

Develop a typed identity/reference scheme: explicit identity vs category, repeated reference to a previously established entity, pronouns, group membership and rank, with lexical escapes for names. Only after identity scope and role reference are established should we attempt multi-clause composition and free-form translations. This will let us reuse already established information rather than repeatedly drawing full entity descriptions.
