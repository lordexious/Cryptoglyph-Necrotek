# V2 passage translation — semantic fidelity and mixed inscriptions

**Status:** Product requirement and design direction. The primary workflow is translation of complete passages into one mixed Necrotek inscription, with a back-translation that preserves intended meaning rather than exact original English wording. This supersedes the earlier proposal to require separate text/numeral/equation/semantic editor modes for normal use. Dedicated editors may remain optional inspection and manual composition tools.

## 1. Acceptance requirement

The primary workflow shall be one text input and one composite script output. The application must recognize concepts, relationships, dates, durations, quantities, mathematical expressions, comparisons, and named or unfamiliar terms within the same passage, then encode them into the appropriate glyph classes in a common inscription. A mixed output may occupy multiple axial lines or columns; it need not occupy one physical line. Numerical and mathematical geometry must retain its existing visual distinction from linguistic geometry.

A conventional back-translation of decoded Necrotek shall communicate equivalent intended meaning, not necessarily the original sentence structure, vocabulary, spelling (except identifiers and names where relevant), punctuation or word order. In the default faithful mode, retain material factual claims, numerical values and units, participant roles, direction, scope, negation, conditions, causal connections, temporal granularity, modality and uncertainty. Do not silently summarize away significant details. An explicitly selected later summarization mode may compress information further, with disclosure. Do not present an uncertain interpretation as a verified fact.

These requirements apply to general-purpose passages. No particular subject domain, example document, source wording, or set of input facts defines the language.

## 2. Input-to-output pipeline

1. Receive the entire passage. Retain the original source as optional document provenance for review; exact wording need not be encoded in the glyph stream.
2. Recognize explicit numeric, mathematical and temporal literals deterministically where unambiguous. Do not silently reinterpret ambiguous dates, identifiers or expressions.
3. Interpret the passage into a typed, connected semantic representation. Use an initial controlled-language grammar plus an optional assisted semantic extractor for unrestricted prose; this is a proposed architecture, not an implemented natural-language parser. A model-assisted extractor must not invent facts or silently fill unknown roles. Preserve or flag unresolved spans, and require review for contradictions or unsupported concepts.
4. Establish document-local entity and event references, roles, predicates, quantifiers and scope. Distinguish identity from category. Retain exact quantities as decimal strings, rational values or typed dates; avoid binary floating-point precision loss.
5. Compile the representation into a **unified mixed glyph sequence**: semantic compounds, numeric magnitude cells, arithmetic expressions, temporal forms, and spelled lexical escapes for unknown proper names or concepts. Every class and attachment must have a declared, visible decode rule. No meaningful source claim may be recoverable solely by storing invisible English text as SVG metadata.
6. Lay out the resulting inscription using the same versioned geometry scene and compound-aware layout, irrespective of input type. Wrap only at legal boundaries; all profiles coexist within the same output. Use class markers and deterministic relation bindings so that a number's meaning and owning entity or event cannot be inferred merely from physical adjacency.
7. Decode the structured script or supported canonical vector representation to its semantic representation and realize it into readable English (or a future language). Compare meaning, not exact wording. Raster/scan OCR remains a separate challenge.

Keep deterministic encoding and decoding independent of optional assisted interpretation. Core browser runtime should remain local-first. An offline controlled parser can support known constructions; unrestricted prose interpretation may require an explicitly optional local or remote language model. No particular model, provider or API is chosen yet. If a remote model is used, disclose external processing and retain a local/manual alternative.

## 3. Domain-independent semantic representation

The intermediate representation must support general documents rather than a fixed list of subject-specific entities or predicates. A versioned registry shall define concepts, acceptable role structures, property types, and available encodings. Newly registered concepts should not require renderer changes.

- **Entities and references:** distinguish a category from an identified entity, group, event or abstract concept. Assign document-local identities where needed, reuse them in later clauses, and keep reference scope explicit.
- **Predication and roles:** record predicate identity, ordered or explicitly named participants, mood, required and optional arguments, properties and contextual qualifiers.
- **Typed values:** represent quantities, exact integers and decimals, rational values, units, dates, intervals, durations, named terms, equations and identifiers. Preserve the difference between a measured value and an identifier, and between a reported amount and an inferred calculation.
- **Clause relationships:** preserve logical coordination, alternative choices, quantification, negation, causal or conditional linkage, temporal ordering, comparisons and scope.
- **Epistemic and temporal context:** express whether something is asserted, queried, commanded, hypothetical, uncertain or attributed to another source; do not infer missing temporal origins or add a precision the source does not provide.
- **Lexical extensibility:** preserve terms that are not yet in the concept registry using an explicit orthographic/phonetic escape or an unencoded-span warning. Do not silently substitute an unrelated known concept.

An English realization may reorder or rephrase the decoded content when doing so does not alter its meaning. The same structured representation can support different natural-language realizations. This is semantic fidelity, not preservation of an English sentence as a hidden payload.

## 4. Mixed-output coverage and remaining glyph grammar

| Information type | Existing design status | Integration requirement |
| --- | --- | --- |
| Integers | A3/B3 base-256 integer prototypes | Use exact magnitudes; attach to a typed role/entity rather than arbitrary adjacent glyph |
| Dates and intervals | Not designed | Encode calendar context, date components, start/end roles and duration units |
| Arithmetic and comparisons | Cradle operators, rational expressions and precedence prototype | Recognize explicit equations in prose; extend decimal, percentage, variable and measurement handling; preserve strict vs non-strict comparisons |
| Named concepts and identifiers | Spelling/lexical escape not designed for the new semantic profile | Preserve term identity without assuming every term maps to an established semantic concept |
| Predicates and participant order | Study 01 R1/02 prototype | Expand the concept registry and support general variable-arity role schemas |
| Entity and event references | Proposed, not designed | Definition, local scope, repeat reference, collective identity and cardinality |
| Time, qualifiers and measured quantities | Partial numerical support only | Typed scoped qualifiers, units, exact decimals, proportions and probability semantics |
| Coordination, cause, negation | Not designed | Scope alternatives, quantifiers, negation, clause-to-clause reference and causal relationships |
| Back-translation | General reference requirement | Full glyph compiler/decoder with visible class boundaries and semantic fidelity tests |

Numbers, dates, equations and semantic relations must be mixed in one output, not split into separate images or independent mode exports. A date is not merely an arithmetic expression; an identifier is not merely a numeric amount. An equation may be represented in its native mathematical profile while value-bearing semantic relationships may express the same meaning through more direct geometry. Reuse shared geometry where consistent, but not the same undecorated topology for ambiguous classes. Semantic role and attachment boundaries are necessary for reliable back-translation. Temporal fields and relation-attachment grammar remain future design work.

## 5. Validation and next implementation gate

The next gate is to define document-local identity/reference and mixed-class binding grammar. Then extend temporal/quantity types, general predicate vocabulary and clause relations, while building the V2 foundation in parallel. Port supported semantic structures and numeric/arithmetic profiles into a common scene compiler as their glyph forms are approved.

Acceptance tests must cover diverse passages and subject domains using original synthetic or otherwise authorized examples. Test semantic fidelity separately from visual and geometric correctness:

- No missing or invented material claims.
- Correct participants, role direction, references and scopes.
- Exact values, units, quantities, dates, inequality directions and relevant precision.
- Correct temporal, conditional, causal, negative and uncertain relationships.
- Equivalent meaning after an English paraphrase and re-encoding, without requiring identical wording.
- Rejection or explicit reporting of unresolved concepts or invalid glyph structures, rather than silent data loss.
- Consistent mixed output across supported layouts and clean export formats.

Use independent test cases to distinguish valid semantic equivalence from changes that alter meaning. Include negative cases with interchanged participants, changed numeric values, incorrect reference binding, changed comparison operators, omitted negation and mis-scoped qualifiers. Do not tailor the grammar or parser to any specific source passage. The complete translator and mixed-profile compiler/decoder have not yet been implemented. This specification makes no production app changes.
