# Axial semantic study 01 — Integrated predication

**Profile:** `axial-semantic@0.1-study1-r1`  
**Status:** Original, experimental geometry for review. No official Necron decoding, no runtime application change. The semantic profile extends the project beyond spelling substitution; the independent legacy, orthographic, phonetic and numerical profiles are retained.

[Progressive composition](semantic-composition.svg) · [Compound anatomy](semantic-anatomy.svg) · [Semantic contrasts](semantic-contrasts.svg)

## Design rationale

The semantic unit is a bounded compound describing a relationship, not a symbol for each English word. A predicate, its target and an optional explicitly typed property form the center of the compound. Other information occupies declared stations. Language-specific glosses are generated from decoded concepts, not recovered as the original English wording.

A compound has an ordered primary axis and meaningful left/right occupancy. Additional branches earn their space by encoding a difference. Two primary nodes and a shared lateral relation anchor are preferred to repeating full independent glyphs. The current inventory demonstrates a small operational-state domain rather than pretending to be a mature natural language.

Example compound:

- Mood: COMMAND.
- Predicate: SET (establish a desired property).
- Target category: CONSTRUCT (no unique identity or count implied).
- Desired property: ACTIVE.
- Target-selection condition: DORMANT prior to the intended operation.
- Command metadata: IMMEDIATE; AUTHORIZATION_ASSERTED.

One gloss is “Immediately activate the dormant construct under authorized command.” More strictly, it expresses an immediate set-active command for a dormant construct with asserted authorization. An authorization marker records the stated context; it neither verifies a sender nor proves access permission. It does not encode rank. The issuer and the individual construct remain unspecified.

## Roles and slots

Reading is top to bottom. Every ordinary compound in this profile has a horizontal class/mood header, two primary nodes connected on the axis (predicate then target), and a short bottom reading-port stem. All five stations are on one grid, no random side offsets. The header is a profile-specific class candidate; it is **not** proof of unambiguous mixing with legacy or other text profiles.

Occupancy masks are printed in left/right order. Absence is deliberately different from an opposite property. Only validated combinations are permitted.

| Row | Station | Neither (00) | Left only (10) | Right only (01) | Both (11) |
| --- | --- | --- | --- | --- | --- |
| 0 | Header half-bar | Invalid | ASSERT | QUERY | COMMAND |
| 0 | Detached metadata nodes | Unspecified | AUTHORIZATION_ASSERTED | IMMEDIATE | Both |
| 1 | Predicate root leaf | STATE | SET | OBSERVE | HOLD |
| 2 | Shared relation anchor | No property | ACTIVE | DORMANT | Reserved |
| 3 | Target root leaf | ENTITY (generic category) | CONSTRUCT | SYSTEM | INSTALLATION |
| 4 | Target-condition branch | No condition | ACTIVE | DORMANT | Reserved |

Rows 0–4 indicate roles, not a universal alphabet. In a STATE proposition the row-2 property is asserted or queried. Under SET it is a desired result; HOLD makes it a maintained property. OBSERVE omits it. The optional row-4 property restricts the target of SET or OBSERVE; it does not assert the operation actually took place. ACTIVE and DORMANT are operational-state concepts, not generic true/false or grammatical negation. The same left/right state distinction is used at both relationship stations.

EXIOUS approved swapping command and assertion (2026-12-20): a full bar is COMMAND, left half ASSERT, right half QUERY. This is a breaking change from the unreleased study 01 header assignment, so revision R1 identifies the mapping. Root-leaf assignments and detached metadata occupancy remain provisional. Do not infer meaning from a mirror except where a station explicitly defines that mapping.

### Valid combinations

- STATE: ASSERT or QUERY; a single row-2 property is required; no row-4 prior condition or command metadata.
- SET: COMMAND; row-2 desired property required; optional row-4 target condition.
- HOLD: COMMAND; row-2 maintained property required; no separate row-4 condition.
- OBSERVE: COMMAND; row-2 absent; optional row-4 target condition.
- Both contextual nodes may be independently absent or present for command compounds only. No node means unspecified, not unauthorized or delayed.
- A category field is mandatory; an unbranched category root refers to a generic ENTITY rather than the absence of a target.
- There is no automatic realization of temporal tense, negation, plurality, actor, destination, individual identity, certainty or quantification.

The study's restrictions prevent a valid-looking shape from being arbitrarily glossed as a different proposition. New features must be assigned independent, scoped syntax rather than changing existing meanings.

## Geometry

- Row pitch 1.025U; primary anchors at (0, 1.025U) and (0, 3.075U), consistent with the I1-R1 2.05U primary pitch.
- Secondary nodes center at x = ±1.35U and exact rows 0, 1.025, 2.05, 3.075 or 4.10U. Every node uses diameter 0.55U except the two primary nodes (diameter 1U).
- Header half-bars extend 0.675U from the axis at row 0, with at least one half present.
- The row-0 detached context rings are on the same side lanes, with a minimum 0.27U visible horizontal separation from a facing header endpoint at the selected stroke. These rings are semantic metadata, not decorative floating pieces.
- The predicate and target leaves attach horizontally to their own primary node. A property uses one secondary node at row 2 connected diagonally to **both** primary-node perimeters. A target condition uses one diagonal from the target to row 4. Lines terminate on circle perimeters.
- The main spine runs from the header to the predicate, between the two primary nodes and from the target to the bottom reading port (0, 4.10U). Do not draw through node interiors.
- 0.13U uniform stroke. Full occupied width (if both outer lanes are used) is 3.38U including rounded outlines. Full occupied height with upper and lower lateral nodes is 4.78U including rounded outlines. Bounds change with occupied features; a layout engine must compute them and leave the existing 1.8U clear word gap between occupied outlines when writing independent units. Do not connect distinct clauses with a bare spine until a clause-combination grammar is specified.
- Semantic compounds are open, not enclosed in the circular/rectangular magnitude frames reserved for numerals. The relation branch may make a small internal loop with the spine, but never wraps the full semantic field.

The main compactness benefit is the shared predicate/target/relationship structure; no fixed compression ratio relative to English is asserted. Text labels and construction guides in the SVG sheets are annotations and not part of the art.

## Example contrasts

| Mood | Predicate | Entity | Property | Condition | Metadata | Gloss |
| --- | --- | --- | --- | --- | --- | --- |
| COMMAND | SET | CONSTRUCT | ACTIVE | — | — | Activate a construct |
| COMMAND | SET | CONSTRUCT | DORMANT | — | — | Set a construct dormant |
| COMMAND | HOLD | CONSTRUCT | ACTIVE | — | — | Maintain a construct active |
| COMMAND | OBSERVE | CONSTRUCT | — | — | — | Inspect a construct |
| ASSERT | STATE | CONSTRUCT | DORMANT | — | — | A construct is dormant |
| QUERY | STATE | CONSTRUCT | DORMANT | — | — | Is a construct dormant? |
| COMMAND | SET | CONSTRUCT | ACTIVE | DORMANT | Immediate; authorization asserted | Immediately activate a dormant construct; authorization asserted |

## Extension direction

The next grammar should handle explicit participant roles (issuer/agent, patient/theme, recipient/destination), semantic category expansion, and scope of conditions, temporal reference, polarity and evidence. Do not add a new meaning to a slot that already represents a different role. For richer categories and unique identity, develop an explicit typed extension or linked concept registry, with orthographic/phonetic escape forms for exact names and unknown concepts. Mixed-profile delimiters and clause boundaries must be reviewed separately. Support for broad natural language is a later phase.

Metadata is separable from primary content but meaning-bearing. Embellishment is deliberately excluded from study 01. A future nonsemantic layer may be removed without changing the decoded compound, including the authority assertion and timing.

## Verification

Run `python3 generate_semantic.py` with Python 3.10+ in any directory; uses only the standard library and the existing project primitive generator. It enumerates the 1,728 proposed field combinations, accepts 192 and rejects 1,536 as outside the current grammar. Each accepted compound has a distinct primitive signature, round-trips to the same typed clause via exact SVG coordinates and connection checks, passes grid checks and the existing straight-geometry clearance validator at 0.13U, and has no interior/interior unclassified straight crossing. The three generated sheets were rasterized and visually inspected.

The decoder is a **reference geometry decoder** for the isolated, canonical, untransformed SVG geometry group, not an independent OCR system, robust arbitrary-SVG decoder, automatic translator, or physical engraving test. It requires exact primitive syntax and re-encodes the observed field occupancies to validate attachment geometry; missing/extra strokes are rejected unless an omission happens to be another valid and different inscription. All mappings are design candidates pending EXIOUS's review.
