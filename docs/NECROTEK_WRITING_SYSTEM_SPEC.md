# Necrotek Writing System Specification

**Identifier:** NWS-0.1  
**Status:** Working draft for review  
**Date:** 2026-12-20  
**Project:** Cryptoglyph-Necrotek  
**Design lead:** EXIOUS

## 1. Purpose and terminology

Necrotek is an original constructed writing system, not a claim to decipher an official Warhammer 40,000 language. English is the initial source language; the engine shall allow additional language profiles. It is intended to be human-decodable, mechanically generatable, and suitable for vector art, engraving, marking, and display.

The words MUST, MUST NOT, SHOULD, and MAY identify proposed normative requirements for this draft, not approvals of unfinished glyph artwork. A **glyph** is one encoded visual unit; a **primitive** is a geometric element; a **compound** combines multiple information-bearing units; an **inscription** is a sequence of compounds and boundaries.

An important distinction is between the writing system (encoding and decoding textual information) and the underlying natural or constructed language (vocabulary and grammar). NWS initially represents English; an independent language is outside the initial scope.

## 2. Reference basis and originality

- Original fan-made Cryptic Language / Times Ultra-New Roman by MAGEEK: https://strolen.com/viewing/Cryptic_Language_-_Times_Ultra-New_Roman
- Tim Hibal's archived Java implementation: http://tim.hibal.org/strolen/times_ultra_new_roman/times_ultra_new_roman_java.zip
- Existing EXIOUS Cryptoglyph-Necrotek renderer: https://github.com/lordexious/Cryptoglyph-Necrotek
- Community visual survey (Short_Dance7616): https://www.reddit.com/r/Necrontyr/comments/191ryta/all_necron_transfers_i_could_find_across_official/
- Community commentary and decoding discussion (Ochmusha): https://www.reddit.com/r/Necrontyr/comments/1iww5w5/the_ultimate_necron_transfer_sheet_decoding_guide/
- Secondary lore reference, Necron Lexicon, Glyphs and Hieroglyphs; cites Codex: Necrons, 7th Edition: https://wh40k.lexicanum.com/wiki/Necron_Lexicon
- Primary lore overview, Warhammer Community, What is Biotransference? (2020): https://www.warhammer-community.com/en-gb/articles/10vZnrg0/what-is-biotransference/
- Primary author interview, Warhammer Community, How the Twice-Dead King Series Offers Deep Insights Into the Madness of the Necron Mind (2021): https://www.warhammer-community.com/en-gb/articles/domBsgPq/how-the-twice-dead-king-series-offers-deep-insights-into-the-madness-of-the-necron-mind/
- Secondary summary of interstitial communication, citing Nate Crowley's The Twice-Dead King: Ruin, chapters 1, 2, 4, 5, 6 and 9: https://wh40k.lexicanum.com/wiki/Interstitial_carrier_wave
- Secondary summary of nodal command, citing Apocalypse, pp. 162–165: https://wh40k.lexicanum.com/wiki/Nodal_Command
- Community reproduction of author comments on light-based nuance, parallel emphasis layers and the analogy to musical notation (treat as indirect author commentary, not a published canonical grammar): https://www.reddit.com/r/Necrontyr/comments/p3fkim

The original fan cipher is the legacy basis; the official transfer sheets supplied by EXIOUS are visual references, not an alphabet or license to reproduce their artwork. The community guide's proposed linguistic interpretations are hypotheses. Lexicanum's account supports the general concept of hierarchical emblems through structural simplification, not a full official decoding key. Do not import, trace, or reproduce official emblem or decal designs. Design original symbols following shared abstract principles; do not imply official affiliation or canonical translation.

### 2.1 Lore-grounded design philosophy

Necrotek MUST remain an original constructed writing system informed by the fictional Necrons' culture, cognition and methods of communication, rather than an assertion that their official script has been deciphered. Its aesthetic should express purpose, not arbitrary alien decoration.

The lore basis is that an ancient organic Necrontyr culture became mechanical through biotransference; surviving minds retain varying degrees of personality and operate under inherited programming and hierarchical command systems. The published fiction describes interstitial carrier-wave communication used for commands, private exchanges and nonfacial emotional signals. Written glyphs and emblems predate the present machine society, and dynastic glyph variants can indicate differences in status. The sources do not establish a complete canonical grammar, alphabet, positional grid, or numerical base. The following are interpretations and project design choices, not claims about canonical symbols.

| Lore characteristic | Necrotek design interpretation |
| --- | --- |
| Ancient culture surviving in mechanical bodies | Combine durable monumental legibility and ceremonial depth with strict reproducible geometry. Preserve a conventional text layer; do not reduce all expression to machine instructions. |
| Mechanized cognition and signal-like communications | Favor deterministic, structured encodings, consistent placement, explicit boundaries, and reversible rules. Optimize for meaningful density rather than maximum visual complexity. |
| Interstitial communication and nonverbal glyph-signifiers | Provide an optional, separately decoded context/emphasis channel alongside primary text or concepts; branch placement can carry explicit scoped qualifiers without changing the primary message. |
| Nodal organization and command hierarchy | Model relationships as defined links and shared anchors. Major glyph families may encode identity, authority, scope and rank through stable, declared additions or omissions. |
| Long-lived records and changing dynastic traditions | Keep versioned registries and compatibility profiles. Favor geometry that remains decipherable in monochrome and permits cultural stylistic variation without altering its underlying meaning. |

The approved geometric principle is **consistent geometric alignment without requiring visual symmetry** (EXIOUS, 2026-12-20). Precision applies to intentional node positions and relations, not enforced mirroring. A glyph may be asymmetric through occupancy of valid positions, directional connections, optional modifiers, and structural branching. Apparent misalignment is not meaningful unless a profile explicitly defines it.

The project SHOULD explore a multi-channel inscription: a central text or concept sequence with optional side-lane modifiers for context, emphasis, relation and hierarchy. Secondary layers MUST have declared scope and identity and MUST NOT be confused with decorative styling or accidental offsets. A later formal grammar may reserve distinct marks for tone (for example assertion, inquiry, urgency or emphasis) and for command/response protocols. These are candidate classes; none imply an approved mapping, official language, or a universal command format. Keep them optional, human-decodable and distinct from the orthographic payload.

### 2.2 Meaningful density and separable embellishment (approved design direction)

EXIOUS (2026-12-20): **Necrotek should look intricate because it is information-dense, not because simple information is rendered with unnecessary complexity.** Mechanical logic, not visual ornamentation, is the starting point. This is a project design interpretation, not a claim about a canonical Necron grammar or uniform Necron behavior.

- **Minimum sufficient geometry.** Use the least elaborate unambiguous structure that expresses the intended information and its scope. Prefer a continuous connection, a shared anchor, a reserved position or a change in topology over adding a new independent mark when the two encodings are equally readable.
- **Complexity is earned.** More complex forms SHOULD correspond to more encoded information, a necessary structural distinction, or an explicitly defined supplementary channel. A simple message need not be visually elaborate; a dense message may become intricate through composition. Do not maximize stroke count or complexity as an aesthetic objective.
- **Information-bearing absence.** Absence, interruption and occupancy MAY carry meaning only at declared, distinguishable positions in a valid structure. For example, in the approved quadrant arithmetic approach, a connected numeric spine without a cradle expresses addition; unconnected neighboring numbers do not.
- **Functional separation of layers.** Distinguish (1) primary text, magnitude or concept data, (2) structural syntax such as scope, classes and boundaries, (3) explicitly scoped metadata such as rank, identity, authority or tone, and (4) optional nonsemantic embellishment. Each information-bearing channel MUST have deterministic decoding. A rank or dynastic marker that conveys information is metadata, not mere ornament.
- **Separable embellishment.** Ceremonial or stylistic accents MAY reflect culture and hierarchy but MUST be perceptually distinguishable from primary payload and grammatical operators. A purely decorative layer MUST be removable without modifying any encoded meaning, including rank if rank is asserted. Reserve its placement or declare its style profile; never allow arbitrary ornament to fill a meaningful empty position or mimic a legal grammatical marker.
- **Prefer reversible rules over elaborate artwork.** A more expressive glyph family SHOULD use reusable primitives, compositional geometry and stable lanes. Compare alternatives using readability, clear space, reversible information content and occupied dimensions, not only aesthetic preference.

Review test for new forms: identify the encoded information or structural role of each feature; identify intentional absence; remove optional decoration and verify that decoding is unchanged; check that the remaining geometry is unambiguous at the supported scale. Ornament is allowed, but is not a substitute for information.

The working numerical precedent is [connected quadrant operators](https://github.com/lordexious/Cryptoglyph-Necrotek/blob/review/namns-quadrant-operators/docs/design/QUADRANT_OPERATORS.md): a bare axial link expresses addition, while occupancy of four cradle quarters provides the remaining operator capacity without independent operator decorations. Circuit and orbital profiles retain the same logical grammar.

The protocol and numeration layers may eventually support bounded message framing and validation (e.g., explicit class/length delimiters and optional check features). Binary numeration is our engineering choice, not an established Necron canonical radix. Do not introduce redundancy or ornaments into the base writing solely for appearance.

## 3. Profiles and compatibility

| Profile ID | Purpose | Round-trip expectation |
| --- | --- | --- |
| crypt-legacy@1 | A–Z substitution derived from the existing Crypt renderer | Case-insensitive normalized letters and supported punctuation; not generally lossless |
| axial-orthographic@0.1 | Compressed but spelling-preserving English encoding, with reversible compounds | Exact normalized grapheme sequence for supported input |
| axial-phonetic@0.1 | Optional phonetic-leaning writing, using sound-based compounds | Reversible to encoded phonemes, not necessarily to exact original spelling |
| axial-semantic@0.1 | Optional original concept glyphs and approved semantic modifiers | Reversible to concept IDs and explicit modifiers, not necessarily to one English phrase |
| nabns@0.1 | Axial binary numeration | Reversible to an exact nonnegative integer |

Legacy MUST remain selectable indefinitely. Its existing glyph mappings, A–Z geometry, period, comma, contextual start/end behavior, and bottom-half ambiguity connector (∪) MUST be preserved in its own profile. All adjacent pairs drawn from D/F/G/S/T use that separator when connectors are enabled. Layout, export and usability fixes may be versioned independently of the alphabet. Existing legacy punctuation is a compatibility baseline, not a specification for the new profiles. The current legacy renderer is case-insensitive and does not support arbitrary Unicode or numerals; these constraints MUST be visible to users.

A new profile MUST NOT silently replace a legacy character or reinterpret a legacy inscription. Each document MUST declare its profile version in structured data and explicitly select any enabled extensions. A human-readable inscription mixing profiles MUST use reserved class markers where the shapes alone do not establish the profile.

## 4. Visual grammar

### 4.1 Primitive inventory

| Primitive | Design role |
| --- | --- |
| Main spine | Primary reading sequence and compound axis |
| Open circular node | Information-bearing root or subsidiary node |
| Small node | Secondary attachment, branch endpoint or feature |
| Cross-tie | Relationship between branches or axial features |
| Straight branch | Modifier; polarity may be encoded by side |
| Diagonal / Z-brace | Structured connection across axial positions |
| Triangular brace | Three-point structured relationship |
| Short notch or barb | Compact feature on a defined attachment point |
| Open arc | Boundary, attachment or modifier; orientation must be explicit |
| Detached aligned feature | Secondary feature with a reserved location |
| Termination feature | Start/end, boundary, or class distinction |

Appearance MUST not itself imply a universal meaning; each profile defines how these primitives map to symbols. A primitive may be a role-neutral graphical element. Color, glow, and stroke thickness MUST NOT encode semantic differences.

### 4.2 Geometry and proportions

The proposed construction unit U equals the diameter of the primary node (100 logical units). Drawing primitives use a common coordinate system with positive x to the right and positive y downward.

| Parameter | Draft starting value |
| --- | --- |
| Spine and branch stroke | 0.18 U |
| Primary circular node diameter | 1.00 U |
| Secondary node diameter | 0.55 U |
| Tight axial anchor pitch | 1.20 U |
| Normal axial anchor pitch | 1.60 U |
| Extra syllable separation | 0.75 U |
| Word clear gap | 1.80 U |
| Typical branch projection | 1.40 U |
| Typical brace length | 1.50 U |
| Common brace angles | 45°, 90°, 135° |
| Initial lateral envelope | x = −3U to +3U |

These are recovered starting proportions from earlier axial-script exploration, not validated minimum manufacturing tolerances. Measurements in this draft refer to centerlines unless stated otherwise. Layout bounds MUST include stroke outlines. The syllable and word gaps are additional clear space between adjacent occupied outlines, not fixed centerline distances. Pitch is nominal and may increase when envelopes require it. Proposed optical overrides MUST be specified in glyph data, not arbitrarily generated.

Small nodes and thin strokes MUST survive clean monochrome rendering. Intentionally detached elements MUST have a defined minimum clearance and anchor relationship. As a provisional prototype clearance criterion, nonjoining strokes should have at least 0.12 U clear space between their visible outlines; exception motifs require explicit validation.


**Grid and alignment (approved principle).** For each new profile, assign each structural node to a named axis or lateral lane and, where a shared horizontal datum is intended, to a defined row or pitch. Centers sharing a lane MUST share its x coordinate; centers sharing a row MUST share its y coordinate, except where the registry explicitly defines a purposeful geometric feature. Asymmetric occupancy and links MAY vary without changing lane coordinates. Repeated nodes that are intended to share a vertical plane MUST NOT drift independently by arbitrary offsets. Off-axis positions are permitted when specified as distinct lanes, angular attachments or documented optical corrections; the system is not restricted to rectilinear links.

The I1-R1 design study retains its asymmetric connection graph while applying provisional side lanes at x = ±1.35U, a 1.025U row pitch and 2.05U primary-node pitch. This is a successful prototype alignment scheme, not a universal fixed pitch or lane count. Other compound families may declare different lane systems; establish a consistent quantized proposal through further visual testing before fixing the global lattice. Reference: [I1 alignment comparison](https://github.com/lordexious/Cryptoglyph-Necrotek/blob/review/nws-0.1-design-atlas/docs/design/i1-alignment-revision.svg).

### 4.3 Density and composition

- The central axis MUST be perceptually dominant, but need not be a solid uninterrupted line. Word gaps MUST break the reading connection.
- Primary and secondary elements SHOULD vary in size and occupied axial length; avoid sequences made only of isolated identical circles.
- Compound glyphs SHOULD share intentional anchors when legal, rather than repeating arbitrary complete characters end-to-end.
- Use asymmetric branches, partial connections, diagonal and Z braces, and freestanding aligned features where they carry a declared role.
- Do not enclose every glyph in a repeating cage. Squares, triangles, and enclosed loops are allowed only when they serve a distinct structural role.
- Crossings MUST be classified as logical junctions or passes; if both can look identical, introduce a distinguishing gap, bridge or node.
- Meaning MUST remain recoverable at the supported visual scale. Use the minimum sufficient, unambiguous geometry. Decorative traces MUST be outside the reading envelope or explicitly marked nonlinguistic, and removing them MUST NOT alter any semantic, syntactic or metadata decoding.
- Where side-lane context modifiers are supported, distinguish the primary content from scoped secondary features; branch ownership, modifier scope, and attachment points MUST be deterministic.

## 5. Reading direction and boundaries

Default text reading is top-to-bottom within each column. Columns proceed left-to-right (matching the current legacy application). If a later profile permits right-to-left columns or rotation, the orientation MUST be declared and the encoded order unchanged.

A word is an axial composition, not a solid line spanning the entire sentence. Within a word, legal joins may share a connection port; clear or reserved boundary features separate words. A newline starts a new column in the default layout. Automatic line breaking MUST NOT split a compound or number unless that profile defines an explicit continuation marker.

Punctuation is encoded as distinct syntax tokens; it MUST NOT be inferred solely from the amount of whitespace. Prioritize period, comma, question mark, exclamation mark, colon, semicolon, apostrophe, quotation marks, hyphen, and balanced parentheses. Numeric punctuation, negative sign, and ordinary text punctuation MUST be distinguished by context or class markers. Each new punctuation mapping awaits original artwork approval.

## 6. Minor glyph grammar (text)

### 6.1 Orthographic layer

The first new profile SHOULD encode spelling-preserving grapheme sequences. Each supported letter has one canonical identity. Common digraphs and clusters may use compounds (candidate sequences: TH, SH, CH, PH, NG, QU), provided expanded spelling can be recovered deterministically. Prefer longest valid matching among registered orthographic compounds within word boundaries, with stable precedence and documented exceptions. The normalized text MUST NOT be silently changed by stylistic compression.

The new profile may define casing, accents, and escapes later. For the first prototype, accept normalized ASCII letters case-insensitively; mark unsupported input or retain its literal token and report it. Never drop it silently.

### 6.2 Phonetic layer

The optional phonetic profile represents a chosen English pronunciation and MAY compress repeated consonants, clusters, and syllables. Silent letters may be omitted only in this profile, not in spelling-preserving mode. Dialect, stress representation and treatment of homophones MUST be declared in the profile. A decodable phonetic string is not guaranteed to recover original spelling (e.g., similar-sounding words may decode to the same phone sequence).

Earlier exploration considered vowel node variants; plosive, fricative, nasal and liquid families; and dense features including notches, cross-ties, Z braces, triangular braces and node chaining. Those family assignments are candidate design directions, not a finalized inventory. Reserve roles for root sound, manner/place feature, syllable start/end, and optional stress. Do not assign glyph geometry until tested for unique decoding and visual quality.

### 6.3 Composition rules

Each glyph declaration includes input sequence, stable glyph identity, topology, entry/exit ports, occupied bounds, permitted neighbors, permitted modifiers and decoding value. A compound MUST specify which features are shared or retained and how to reverse the operation. If two combinations collide visually, add a separator or disallow the combination. Legal topology takes priority over maximum density.

Words retain their input order. An explicit grammatical marker may be attached to a designated port, but it cannot change the source meaning without user-selected interpretation. New syntax and a standalone constructed-language grammar are separate later decisions.

## 7. Major glyph grammar (concept and hierarchy)

Major glyphs are original, recognizable semantic units. Each comprises a stable root plus optional, explicitly scoped feature slots. These slots may include category, relation, role, status, plurality, intensity, negation, or rank. The exact inventory and meaning are provisional.

A hierarchy is modeled as a rooted family with ordered extension slots. A simplified version MUST retain the identifying root; each added or removed feature MUST correspond to one declared distinction. A missing modifier may mean a default only if the specification says so. It is not lawful to independently remove arbitrary geometry and infer meaning.

Major glyphs may appear standalone or embedded in inscriptions with a reserved boundary/class distinction. Their decode output is a concept ID with modifiers, and a language-specific gloss chosen by the user; do not claim a one-to-one translation where concepts are context-dependent.

Prototype example (abstract identifiers only):
- ENTITY: root of a family.
- ENTITY + ROLE.ARCHIVE: an archival entity.
- ENTITY + ROLE.ARCHIVE + RANK.2: an archival entity of rank 2.
- Removing RANK.2 returns the default-rank archival concept.

These are illustrations of syntax, not approved glyph meanings or official in-universe insignia.

## 8. Axial Binary Numeration System (NABNS)

### 8.1 Core, retained from prior rulebook

One number is one composite glyph, not a sequence of decimal digit glyphs. The core is base 2. On a single spine, a bit marker present = 1, marker absent = 0. Bit positions are counted bottom-to-top; the lowest slot has weight 2⁰. Zero is an intact, framed spine with no active bit markers. The writing direction of the surrounding text remains top-to-bottom; internal bit order is deliberately bottom-to-top.

The default width is 8 positions, covering 0–255. Widen to 16, 32 or 64 positions as needed. Larger values and multi-spine forms are reserved for later specification; the initial machine encoding MUST reject any value exceeding the supported width rather than truncate it. Optional groups of three are a readability aid, not a change to base 8. The incomplete most-significant group is allowed.

### 8.2 Candidate visual implementation (requires approval)

- A straight axis with distinctive, mutually different numeric top and bottom delimiters.
- A fixed, evenly spaced series of bit slots, with a declared pitch and known slot count; width identifiable from the full framed geometry.
- A 1 is represented by one marker attached to the right of its slot, initially proposed as a short angular branch ending in a small open node. A 0 has no active branch.
- Optional grouping markers occur between slots after every three bits counted upward from the bottom. They MUST remain distinguishable from bit markers and MUST NOT consume a bit slot.
- Text or semantic branches cannot attach at bit-slot positions. Numeric sign and fractional features, when designed, must use reserved positions outside the magnitude region.
- Delimiter artwork, bit-marker shape, grouping marker form, parity/checksum features, multi-spine layout and radial expansion are not finalized.

This corrects an earlier illustrative mockup in which zero was shown as an active left-side mark: the established NABNS rule is marker absence for zero.

### 8.3 Encoding and conformance examples

A decimal input integer is parsed as a whole token using arbitrary-precision arithmetic. Choose the shortest allowed width at least 8 bits and sufficient for the value. Generate all slots, including leading zeros. Given bit bᵢ at bottom-index i, decode as the sum of bᵢ × 2ⁱ. The representation below is ordinary binary notation with the highest weight on the left; visually it corresponds to the top-to-bottom slots.

| Decimal input | Width | Binary magnitude (top → bottom) | Active bit indices (bottom = 0) |
| ---: | ---: | --- | --- |
| 0 | 8 | 00000000 | none |
| 1 | 8 | 00000001 | 0 |
| 5 | 8 | 00000101 | 0, 2 |
| 8 | 8 | 00001000 | 3 |
| 20 | 8 | 00010100 | 2, 4 |
| 42 | 8 | 00101010 | 1, 3, 5 |
| 255 | 8 | 11111111 | 0–7 |
| 256 | 16 | 0000000100000000 | 8 |
| 65,535 | 16 | 1111111111111111 | 0–15 |
| 65,536 | 32 | 00000000000000010000000000000000 | 16 |

Example 20: the encoded object is a single magnitude with 8 slots and two active markers. Its value is 2² + 2⁴ = 4 + 16 = 20. Grouped for readability from the most-significant side, the same bits are 00 | 010 | 100.

First implementation: nonnegative decimal integers with no separators other than token boundaries. Preserve raw input in structured documents, including leading zeros when the value and lexeme differ. Fractions, negative values, signed positive values, scientific notation, currency, and formatted decimal text require explicit numeric grammar in a later version; report unsupported formats rather than interpreting them incorrectly.

## 9. Typed token stream and renderer architecture

Implementation SHOULD remain browser-based and local-first, retaining index.html as the user-facing entry point. Avoid duplicating geometry across output formats. A declarative registry and pure tokenization, layout and validation functions should be reusable from the app and tests. The existing v1.1 export candidate is related but not a prerequisite to approve this document.

Pipeline:
1. Preserve raw source and selected profile versions.
2. Normalize and tokenize text, punctuation, whitespace and valid numeric tokens with source offsets.
3. Resolve glyphs and legal compounds using profile data.
4. Compose typed geometry with explicit ports and collision rules.
5. Calculate occupied bounds, wrapping and output transforms.
6. Render preview, PNG and clean SVG from the same resolved primitives.
7. Export optional structured inscription data for reliable reopening and decoding.

Example structured data (illustrative; artwork withheld):

```json
{
  "schema": "necrotek.inscription@0.1",
  "textProfile": "axial-orthographic@0.1",
  "numberProfile": "nabns@0.1",
  "source": "20",
  "tokens": [
    {
      "type": "number",
      "source": "20",
      "value": "20",
      "width": 8,
      "bitsTopToBottom": "00010100",
      "activeBitIndices": [2, 4]
    }
  ]
}
```

Store integers as strings in serialized data to prevent platform precision loss. Stable glyph IDs, profile versions and modifier IDs are independent of the display font. Rendering styles are not linguistic data.

## 10. Decoding and extensibility

Structured decoding MUST reconstruct the normative token values without relying on OCR or SVG drawing order. Clean SVG SHOULD preserve optional, nonvisual metadata when specifically requested; clean vector geometry must still function without it. Image-only decoding is a different feature and must report ambiguity instead of guessing.

A glyph registry MUST include stable IDs, version, class, mapping, component topology, ports, shape commands, advance, clearances and inverse mapping. New user dictionaries use namespaced IDs. New mappings MUST be validated for duplicate IDs, ambiguity, unknown primitives and illegal attachments. Do not execute arbitrary scripts from extension files.

New release versions distinguish additions, compatibility changes, and geometric corrections. Existing inscriptions should load using their recorded profile versions. Keep an explicit migration record where behavior changes.

## 11. Review and validation gates

Before approving a candidate glyph set:

- Render all isolated glyphs in monochrome and representative sizes.
- Render frequent words, mixed-length words, all valid connector pairs, and deliberately ambiguous pairs.
- Compare the same inscription at several scales and stroke widths, including black/white inversion.
- Inspect deliberate junctions, crossings, detached elements, word breaks, overlapping outlines and column boundaries.
- Check each declared node center against the applicable lane/row rules; verify that asymmetric features remain intentional and that a geometric alignment correction does not silently alter the encoded connection graph.
- Where a context or emphasis layer is proposed, validate its explicit scope and independent decode; do not infer meaning from arbitrary offsets, color or glow.
- Verify geometry equality across SVG and Canvas outputs, independent of styling.
- Run round-trip checks for supported orthographic strings, compounds, numbers, boundaries and declared semantic modifiers.
- Exhaustively round-trip 0–255 and test each supported numeric width boundary; include 0, 20, 255, 256 and the largest allowed value.
- Reject unsupported characters, invalid topology, out-of-range values, misplaced modifiers and malformed numbers with explicit diagnostics.
- Compare candidate glyph topology with the visual references to evaluate density and aesthetic fit, not to duplicate any official artwork.
- Test physical output separately for material, process, line thickness and clearance; no fixed universal manufacturing tolerance is assumed.

## 12. Proposed release sequence and open decisions

| Milestone | Deliverable | Approval gate |
| --- | --- | --- |
| A | NWS-0.1 architecture and terminology | Approve this specification |
| B | Original primitive atlas, spacing and connection samples | Inspect and approve sample glyph structures |
| C | NABNS single-spine prototype and reference chart | Confirm marker, delimiter, grouping geometry and 8/16-bit layouts |
| D | Orthographic minor glyph inventory and compounds | Verify uniqueness, round-trip and density |
| E | Phonetic experimental profile | Decide dialect, sound inventory, stress and lossy-mode behavior |
| F | Major glyph family and modifier dictionary | Agree scope, compositional syntax and class markers |
| G | Unified interactive editor, dictionary, decoder and exports | Browser, accessibility and regression checks |

Open decisions: exact original glyph shapes, major/minor distinction marker, numeric delimiter pair, bit/optional grouping markers, punctuation assignments, cross-tie/junction conventions, compound inventory, language profile details, signed/fractional numeration, and validation thresholds after visual trials. These are deliberate design gates, not missing features falsely described as implemented.

No application behavior changes are made by this specification. Begin the next milestone with an original primitive atlas and actual candidate inscriptions, compare them against the abstract visual principles, and approve geometry before implementing it in the live renderer.
