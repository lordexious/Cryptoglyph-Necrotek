# NWS-0.1 design laboratory

This is milestone B of the draft [Necrotek Writing System Specification](../NECROTEK_WRITING_SYSTEM_SPEC.md). All artwork here is original geometry created for this project. The sheets provided as references are not traced or reproduced. IDs are structural labels, not established letter, phoneme, or semantic assignments.

## Visual review

- [Primitive atlas](primitive-atlas.svg) — 12 components: axial spine, node sizes, notch, angular branch, cross-tie, Z-brace, triangular brace, open arc, detached feature, joined crossing and nonjoining crossing.
- [Compound studies](compound-studies.svg) — six reusable motif candidates (F1–F6), two modular inscriptions, and an original integrated shared-anchor cluster (I1) in a third inscription.
- [Stroke study](stroke-study.svg) — I1 at 0.10U, 0.13U, and 0.18U stroke weights, plus reduced-scale views.
- [I1 node alignment revision](i1-alignment-revision.svg) — original irregular geometry versus the revised grid-aligned asymmetric compound.

All figures are SVG, with vector artwork, readable monochrome strokes, and no glow or embedded raster images. The labels, card backgrounds, and pale construction guides are presentation elements, not part of the glyphs.

## Observations and decisions for review

- The integrated cluster I1 is the strongest candidate for the long-term axial visual language: three primary nodes use common secondary bracing rather than three independently framed glyphs. I1 measures 6.25U vertically; three separate 3.3–3.7U modules would occupy approximately 9.9–11.1U before word spacing. This comparison measures geometry only, not equivalent information content.
- I1 revision 1 preserves the original asymmetric connection graph but aligns all lateral nodes to fixed x = ±1.35U lanes and all node centers to a common axial row grid (1.025U pitch). The 3 primary nodes are two rows apart (2.05U pitch). Offsets are permitted when they designate a different intentional lane or row, not as arbitrary drift in a shared alignment.
- F1–F6 remain useful as component families. Connecting them at ports produces a legible axial rhythm, but repeated modules alone can look mechanically repetitive.
- Use an explicit small junction ring for four-way crossings. A nonjoining pass is represented with an interruption. The terminal markers and detached-feature meaning remain provisional.
- Default candidate stroke is 0.13U, a design experiment departing from the specification's proposed 0.18U starting width. All three illustrated stroke ratios passed the limited straight-geometry checks; 0.13U preserves more interior negative space than 0.18U. The final value is not approved.
- Whitespace between words is 1.8U clear between rounded stroke caps in these studies. No vertical spine crosses a word boundary. Column rhythm is top-to-bottom.
- Primary node diameter is 1U; most secondary nodes are 0.55U. Small junction markers and one detached mark are special-size prototype elements.
- Shared ports have coincident endpoints and are visually connected. The SVGs are not boolean-unioned manufacturing paths.

## Reproduction and verification

Run:

```sh
python3 generate_design.py
```

The standard-library generator verifies input/output ports, checks that connected circles do not overlap, tests minimum 0.12U circle-to-circle and nonincident straight-segment-to-circle clearance at each motif's selected stroke, checks interior straight-segment intersections, and parses generated SVG XML. These checks were run successfully on seven motif/cluster designs at 0.10U, 0.13U and 0.18U. The final sheets were rasterized and visually reviewed for card spacing, overall composition and unintended overlaps. I1 revision 1 additionally validates every node center against the lane/row grid and checks that the original asymmetric connection graph is unchanged.

This is not a complete CAD-grade collision analysis: arbitrary arc clearance, all near-parallel line clearances, all cross-module combinations, boolean joining, print/engraving tolerances, and phonetic/semantic uniqueness are not yet exhaustively verified. No runtime application changes are included.

## Next review

1. Select the modular/linked versus integrated shared-anchor direction (or both for different use cases).
2. Approve preferred stroke ratio and the crossing distinction.
3. Design original numerical delimiters and binary marker variations.
4. Test sample numerals, then assign reversible orthographic mappings to candidate compound forms.
