# Cryptoglyph-Necrotek V2 — application integration review

**Status:** Architecture recommendation and measured compatibility audit, not a production release.  
**Baselines:** main `index.html` v1.0.0 (blob `bb4acbbad288bbb64de06c3981d586677f48f0f9`), [v1.1 layout/export draft](https://github.com/lordexious/Cryptoglyph-Necrotek/pull/1) (index blob `6b10a6b02d1c4316bb9c31435313c3bd51812e82`), [semantic relations draft](https://github.com/lordexious/Cryptoglyph-Necrotek/pull/11).  
**Recommendation:** Clean V2 engine with legacy profile compatibility. Preserve proven UI behavior and the offline browser-first distribution; do not extend the character mapper into a combined parser.

## 1. Findings on current source

The main app implements a case-insensitive A–Z plus period/comma substitution with context-dependent letter connectors. Input is split on whitespace and processed character by character; invalid characters fall through without visible geometry. The preview is a canvas; SVG export replays its layout separately, uses the preview dimensions and scales coordinates independently of stroke. Content can exceed the visible/export area. The main branch's index is unchanged on the semantic-relations review branch. No new numerical or semantic renderer is currently wired in.

The v1.1 candidate already introduces a shared geometry record, unsupported-character warnings, better whitespace behavior, fit preview, full-composition PNG/SVG frames, transparent background and eight passing Node geometry tests. Keep these behaviors. Its Scene/GeometryRenderer currently handles line, ellipse and top/bottom half arcs only. In particular, its paint/append fallback assumes bottom-half arc; it cannot be extended by merely feeding unknown arbitrary arc/path primitives into the old recorder. New orbital crescents, quarter cradles, capsule contours, and exact scope rails need explicit general paths/arcs, bounds, and transforms. The v1.1 branch has not been merged and its tests are not a full browser regression suite.

### Direct execution of the app's rendering core

| Source input | v1.0 geometry | v1.1 geometry |
| --- | --- | --- |
| 20 | 0 primitives; silently omitted | 0; reports unsupported digits |
| 2 + 3 × 4 = 14 | 0 primitives; silently omitted | 0; reports unsupported characters |
| Construct 20 | 61 primitives, same visible letter geometry as Construct | 61; reports unsupported digits |
| Construct | 61 primitives | 61 |

This is a source-level Node exercise of the actual renderer, not a browser screenshot or a deployment test. Unsupported source must never be silently erased or misinterpreted in V2.

## 2. Geometry and layout stress audit

Reference U = 25 px (legacy large node diameter); new stroke = 0.13U = 3.25 px. Inkscape queried visible bounding boxes on the generated original SVG geometry, including stroke. Values are illustrative at this scale and change proportionally with U; they are not fixed UI pixel requirements.

| Compound | Bounds (width × height, px) |
| --- | --- |
| 20, A3 circuit or B3 orbital | 88.25 × 88.25 |
| 65,535, A3 circuit | 88.25 × 149.50 |
| 65,535, B3 orbital | 88.25 × 153.25 |
| 2^64−1, A3 circuit | 88.25 × 517.00 |
| 2^64−1, B3 orbital | 88.25 × 543.25 |
| 2 + 3 × 4 = 14, B3 | 109.70 × 448.25 |
| 2 × (3 + 4 × (5 + 1)) = 54, B3 | 139.25 × 680.75 |
| Integrated semantic command (condition + two metadata nodes) | 84.50 × 119.50 |
| BELONG assertion | 68.38 × 157.00 |
| TRANSFER assertion | 84.50 × 208.25 |
| TRANSFER command, immediate | 84.50 × 215.125 |

At U=25, the v1.0/v1.1 default 90 px column pitch is smaller than the orbital nested-expression width by 49.25 px. This is an envelope overlap risk, not proof every adjacent pair will collide. At fixed 500 px preview height a full uint64 field or long connected expression can exceed the available vertical extent. V2 must compute each compound's actual left/right/top/bottom ink extents including stroke, and derive column-to-column axis spacing from the actual extents of adjacent columns plus a declared minimum clear gap. Do not equate a legacy column-axis pitch slider with actual free space.

Keep numerical cells, semantic clauses and scope-linked expressions atomic for layout. Wrap only at declared block/compound boundaries. If a compound exceeds the selected column height, show overflow and fit/scroll; never split its spine, enclosure, or scope arbitrarily. Explicit continuation syntax is a later feature. Export the entire document independently of viewport zoom and clipping. Use one scene for preview, SVG, and PNG. Optional preview glow must never affect decoding or clean SVG artwork.

The v1.1 one-column/no-wrap core records 350 primitives and 2,476 px centerline height for the spelling-preserved phrase "Immediately activate a dormant construct under asserted authorization." The integrated semantic command uses 119.50 px stroke-inclusive height at the same nominal diameter. This illustrates the potential compactness of constrained concept encoding (about 20.7× shorter axially in this example, not a universal ratio or a lossless English-text equivalence). The semantic gloss has no unique identity, articles or exact wording encoded. Retain the original source where available.

The experimental geometry was validated at 0.13U; the legacy 1–6 px stroke slider at U=25 allows up to 0.24U. In the current narrow scope geometry, the 0.12U clearance at 0.13U falls to roughly 0.01U at 0.24U. New profiles need profile-aware stroke limits (initially fixed at 0.13U or validated values), with preview zoom scaling all geometry and strokes together. Do not promise that arbitrary glow/line weight remains legible.

## 3. V2 input and editing model

Do not conflate deterministic transliteration with natural-language interpretation. A first useful build has four explicit input modes/typed blocks.

| Editor | User input | Authoritative output/behavior |
| --- | --- | --- |
| Legacy text | Any supported A–Z, period/comma, spacing | Existing geometry and explicit warnings for unsupported characters; no surprise reinterpretation |
| Number | Whole signed integer, chosen circuit/orbital presentation | Exact integer, canonical base-256 cells; preserve source lexeme separately, including leading zeros |
| Equation | Controlled arithmetic notation; parentheses and defined operators | Exact expression AST, quadrant operators, necessary scope rails; optional exact evaluation with domain/size diagnostics |
| Semantic composer | Mood, predicate, property and role-specific participant controls; optional flags | Typed concept graph and readable, generated gloss; unknown/unsupported concepts require explicit entry or later spelling escape |

A free-form text-to-semantics translator is a separate capability. The established predicates and categories do not cover unrestricted English. A controlled natural-language parser or optional suggestion layer may propose a semantic clause, but the user must be able to verify the resulting roles, properties and scope before replacing/source-exporting it. Never imply the geometry uniquely reconstructs the original sentence. Keep source text and the normalized representation together. A clause with asserted authority is not authenticated.

In the first editor, modes can be selected without silently re-parsing or replacing the previous mode's input. A block list can combine explicitly typed objects inside the document model. Mixed-profile **inscriptions** should not be generally enabled for geometric interchange until class markers and cross-profile spacing/decoding rules are reviewed. Enclosed numbers are a promising distinct class; legacy and semantic symbols share primitive forms, so shape alone does not establish every class boundary. No implicit parsing of decimal points, dates, codes, IDs, thousands separators, ambiguous operators or unsupported units. Prefer explicit selection and clear error/escape handling.

## 4. Proposed internal architecture

Keep a small browser-only runtime, with independent source modules and a build that can still emit a static, offline-compatible single HTML file plus assets if desired. The design generator Python code is reference/test data, not browser runtime. Port reviewed encoders/decoders into isolated JavaScript/TypeScript modules with matching test vectors.

```text
Editor / typed source blocks
        ↓
Profile-specific tokenizer / parser / semantic validation
        ↓
Versioned document model (typed values, roles, metadata, exact source)
        ↓
Profile registry → deterministic glyph compiler
        ↓
Scene primitives (paths, lines, circles, arcs, groups, ink bounds)
        ↓
Compound-aware layout (columns, gaps, orientation, explicit overflow)
        ↓
Canvas preview · SVG · PNG · structured document save/load
```

Suggested internal block model (illustrative, not frozen API):

```json
{
  "schema": "necrotek.document@0.1",
  "blocks": [
    {"type": "legacy", "profile": "crypt-legacy@1", "source": "Construct"},
    {"type": "number", "profile": "namns@0.1-quadrants", "source": "20", "integer": "20", "style": "orbital"},
    {"type": "semantic", "profile": "axial-semantic@0.1-study1-r1", "mood": "command", "predicate": "set", "target": "construct", "property": "active", "precondition": "dormant", "immediate": true, "authorization_asserted": true}
  ]
}
```

The profile IDs for the future unified runtime are illustrative and must be made consistent with the final registry; style A3/B3 names should not be conflated with numeric semantic version. Store integers as exact decimal strings on disk, BigInt in JavaScript; signed 64-bit magnitude range already exceeds Number's safe integer limit. Use rational numerator/denominator pairs and bounded exact arithmetic instead of JS floating point or eval. Parse to an AST and preserve operator meaning, scope, and source lexeme. Reject unsupported constructs with precise diagnostics, not approximate without consent.

A typed reference model, stable IDs, source offsets and schema versions must be supported before implementing identities or pronouns. Reference binding/scope has yet to be specified; do not add speculative implicit identity to current role fields. Keep style/ornament metadata separate from information-bearing features; geometry compilation must know which marks are semantic and which are optional style. Avoid parsing arbitrary SVG as executable code. Structured document decoding and geometry decoding are different tools; optical reading is a later task.

## 5. Interface continuity and changes

Retain the two-pane editor/preview workflow, quick presets, resizable preview, color, scale, preview glow, inverse/transparent export, copy and SVG/PNG export. Add document save/load, profile-aware panels, validation/decoded gloss, actual glyph/compound boundary inspection, and export dimensions. Separate actual composition scale from fit/zoom. Replace absolute X offset with alignment/margin or advanced translation; replace fixed axis pitch with true clear column spacing. Show connector toggle only for legacy; required grammar marks cannot be disabled as though decoration. Reserve explicit style choice for orbital/circuit numeric profiles. Offer a clean-art view without construction guides, labels, or glow. Do not overload the first version with speculative modes.

## 6. Integration plan and acceptance gates

1. **Engine foundation and legacy parity:** exact legacy geometry fixtures (all 26 letters, punctuation, connector pairs, whitespace and wrapping); typed registry; generalized vector paths/arcs, consistent stroke-aware bounds, one scene, save/load, full export.
2. **Numbers and math:** browser-native exact integer/rational tests for 0–255, radix transitions, negative and 64-bit boundaries; equal logical values across both styles; algebraic parser round-trip of declared scope; reject unsupported domains/decimal syntax; preserve independent numbers vs connected expressions.
3. **Semantic editor:** port study 01 R1/02, controlled role-aware compose and decode, validate all 192 and 8,600 supported source structures against reference geometry, confirm command/assertion header revision. No broad English translator in this gate. Reconcile expanded entity registry with two-anchor clause profile.
4. **Identity and references, broader vocabulary, mixed profiles:** develop these specifications independently; resolve scope/namespace and visual class boundaries before mixed inscription export/geometry decoding. Continue scientific units and ornament only after required semantic structure is stable.
5. **Release QA:** test desktop/mobile preview, resize, actual-scale overflow, long inscriptions, column gap, glow-free vector and transparent PNG, browser download/clipboard and local-file operation; check Canvas/SVG parity at several sizes; retain versioned document migrations. Publish only after review.

**Recommendation:** build V2 in a separate draft branch as a clean implementation, retain V1.0 until the new core achieves legacy parity, and use the v1.1 fixes as proven requirements rather than merging stacked experimental drafts blindly. No app changes were made by this review.

## Reproduce measurements

Run `python3 docs/design/audit_app_integration.py` on this review branch, with Node.js and Inkscape installed. To inspect the v1.1 candidate instead, pass `--index /path/to/v1.1/index.html`. The script executes only the extracted legacy core in Node, and measures the pure Python design generators' SVG groups; it does not integrate those generators into the live browser runtime. Results above were verified for both baseline sources. The separate Node tests for v1.1 passed 8/8.
