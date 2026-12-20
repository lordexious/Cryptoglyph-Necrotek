# V2 passage translation — semantic fidelity and mixed inscriptions

**Status:** Updated product objective following EXIOUS's clarification: translate complete prose passages into one mixed Necrotek inscription, with a back-translation that preserves intent and material facts rather than the exact original English wording. This supersedes the earlier proposal to require separate text/numeral/equation/semantic editor modes for normal use. Dedicated editors may still exist as optional inspection and manual composition tools.

## 1. Acceptance requirement

The primary workflow shall be one text input and one composite script output. The application must recognize natural-language concepts, relationships, dates, durations, quantities, mathematical expressions, comparison thresholds, and named or unfamiliar terms within the same passage, then encode them into the appropriate glyph classes in a common inscription. A mixed output may occupy any number of axial lines/columns; it need not be physically a single line. Numerical and mathematical geometry must retain its existing visual distinction from linguistic geometry.

A conventional English translation of decoded Necrotek shall communicate equivalent intended meaning, not necessarily the original sentence structure, vocabulary, spelling (except identifiers/names where relevant), punctuation or word order. In the default faithful mode, retain material factual claims, quantities/units, participant roles, direction, scope, negation, conditions, causal connections, time granularity, modality and uncertainty. Do not silently summarize away significant details. An explicitly selected later summarization mode may compress information further, with disclosure. Do not present an uncertain interpretation as a verified fact.

The user's sample is a passage-translation test fixture, not an independent scientific or clinical assessment. Its supplied measurements and statements are authoritative for this test, even when input figures differ across clauses.

## 2. Input-to-output pipeline

1. Receive the entire passage. Retain the original source as optional document provenance for review; exact wording need not be encoded in the glyph stream.
2. Recognize explicit numeric/math/temporal literals deterministically where unambiguous. Do not silently reinterpret ambiguous dates, identifiers or expressions.
3. Interpret the passage into a typed, connected semantic representation. Use an initial controlled-language grammar plus an optional assisted semantic extractor for unrestricted prose; this is a proposed architecture, not an implemented natural-language parser. A model-assisted extractor must not invent facts or silently fill unknown roles. Preserve or flag unresolved spans, and require review for contradictions or unsupported concepts.
4. Establish document-local entity/event references, roles, predicates, quantifiers and scope. Distinguish identity from category. Retain exact quantities as decimal strings, rational values or typed dates; avoid binary floating-point precision loss.
5. Compile the representation into a **unified mixed glyph sequence**: semantic compounds, numeric magnitude cells, arithmetic expressions, temporal forms, and spelled lexical escapes for unknown proper names or concepts. Every class and attachment must have a declared, visible decode rule. No meaningful source claim may be made recoverable solely by storing invisible English text as SVG metadata.
6. Lay out the resulting inscription using the same versioned geometry scene and compound-aware layout, irrespective of input type. Wrap only at legal boundaries; all profiles coexist within the same output. Apply class markers/deterministic relation bindings so that a number's meaning and owning entity/event cannot be inferred merely from physical adjacency.
7. Decode the structured script or supported canonical vector representation to its semantic representation and realize it into readable English (or a future language). Compare meaning, not exact wording. Raster/scan OCR remains a separate challenge.

Keep deterministic encoding/decoding independent of optional assisted interpretation. Core browser runtime should remain local-first. An offline controlled parser can support known constructions; unrestricted prose interpretation may require an explicitly optional local or remote language model. No particular model/provider/API is chosen yet. If a remote model is used, disclose external processing and keep a local/manual alternative.

## 3. User-provided reference passage: worked semantic representation

The [reference fixture](excerpt-semantics.json) manually encodes the study passage (extraction is deliberately not claimed to be automatic).

### Assigned cohort and treatment groups

| Local group reference | Regimen | Randomly assigned |
| --- | --- | ---: |
| G1 | Oseltamivir, duration 5 days | 162 |
| G2 | Oseltamivir, duration 10 days | 156 |
| G3 | No antiviral | 124 |

Assignment event E1: between March 1, 2020 and March 13, 2026; population 442 participants; setting 139 sites across 18 countries; random assignment to the three groups. The sum 442 is consistent with the group counts but the population is retained as a stated fact. The supplied dates are represented as Gregorian ISO dates in this fixture; a universal cultural calendar conversion has not been designed.

### Analysis and causal decision

- E2: scheduled adaptive analysis.
- E3: at E2, for **each** of G1 and G2, the predefined inferiority criterion was met: probability of that treatment being the optimal treatment in the influenza antiviral domain strictly less than 0.2 percent. Preserve the strict comparison, percent unit, probability meaning and proposition; do not replace it with a claim of statistical significance, comparative mortality, treatment equivalence or another conclusion.
- E4: E3 triggered cessation of **recruitment**, not discontinuation of treatment or cessation of follow-up.

For the threshold, 0·2% is normalized to the same exact decimal value 0.2%; a percent probability is not the same value as probability 0.2. The existing integer/rational arithmetic study has not implemented arbitrary decimal, percentage or probability units yet.

### Outcomes

| Local group reference | Deaths | Denominator | Reported percentage |
| --- | ---: | ---: | ---: |
| G3 | 17 | 124 | 14% |
| G1 | 32 | 162 | 20% |
| G2 | 30 | 155 | 19% |

Scope: **by day 90**. The reference does not infer what event defines time zero. The assigned count of 156 for G2 differs from the outcome denominator of 155; preserve both rather than inventing a reason or replacing one with the other. Percentages are retained as reported, not recalculated or substituted for the counts.

Each group is declared once and referenced by subsequent clauses. G1/G2/G3 and E1...E5 are internal fixture IDs, not finalized glyphs, numeric magnitudes, names or proof of globally unique identity. A reference definition/scope grammar is the next major design task.

## 4. Mixed output coverage and remaining glyph grammar

| Information type | Existing design status | Integration requirement |
| --- | --- | --- |
| Integers (442, 162, 156, 124, 139, 18, 90, etc.) | A3/B3 base-256 integer prototypes | Use exact magnitudes; attach to typed role/entity rather than arbitrary adjacent glyph |
| Dates & intervals | Not designed | Encode year/month/day and calendar context; use a distinguishable temporal form, start/end roles and duration units |
| Arithmetic and comparisons | Cradle operators, rational expressions and precedence prototype | Recognize explicit equations in prose; extend decimal/percentage/variable/measurement handling, preserving threshold strictness |
| Treatment labels and domain | Spelling/lexical escape not designed for the new semantic profile | Preserve named term identity; do not force unrelated known concepts |
| Predicates and participant order | Study 01 R1/02 prototype | Extend dictionary for assign, analyze, meet criterion, cease recruitment, outcome; support general variable arity |
| Entity references and repeated groups | Proposed, not designed | Definition, local scope, repeat reference and group cardinality |
| Time, comparison, qualifiers, percentages | Partial/numeral only | Typed scoped qualifiers, measurement units, exact decimals and ratio/probability semantics |
| Coordination, cause, negation | Not designed | Scope group alternatives, quantifier EACH, absence of entire treatment class, event-to-event references and cause |
| Back-translation | Reference structure realization only | Full glyph compiler/decoder with visible class boundaries and semantic fidelity tests |

Numbers, date, equations and semantic relations should be mixed in one output, not split into separate images or independent mode exports. A date is not merely an arithmetic expression; an identifier is not merely a numeric amount; an equation may be represented in its native mathematical profile while value-bearing semantic relationships may express the same meaning in more direct geometry. Reuse shared geometry where consistent, but not the same undecorated topology for ambiguous classes. Semantic role and attachment boundaries are necessary for reliable back-translation. Propose temporal fields and relation attachment grammar after reference identity is established; no invented finalized date glyph is introduced here.

## 5. Validation and next implementation gate

Run `node --test docs/design/semantic_excerpt_test.mjs` from the repo root. Five reference tests check local entity resolution, study dates and assignment counts, threshold scope/unit/comparison, death counts/denominator discrepancies/reported percentages and deterministic English realization from typed records. This is a manually authored semantic fixture and a narrowly scoped English realizer, **not** a successful automatic English-to-glyph-to-English round trip, a natural-language parser, a canonical Necron translation, a medical interpretation, or an implemented application feature.

The next gate is to design the document-local identity/reference and mixed-class binding grammar against this fixture. Continue with temporal/quantity types, general predicate vocabulary and clause relations. V2 foundation may be built in parallel. Once these glyph forms exist, port supported semantic structures and numeric/arithmetic profiles into one scene compiler; test output of this passage and other diverse examples. Unsupported claims must be preserved as explicit lexical fallback or flagged, never silently lost. Gold semantic fixtures are unit tests, not the only supported passage.

Track faithfulness separately from visual/geometry correctness: no missing or invented material claims, correct participants and scopes, accurate values and units, meaningful uncertainty, and a readable paraphrase generated from the decoded script representation. Validate with alternative paraphrases of the same passage and negative cases that swap denominators, reverse roles, change less-than to less-than-or-equal, omit class negation, or move causal scope. Independent of rendering, compare semantics, not English string equality. No production app files changed by this study.
