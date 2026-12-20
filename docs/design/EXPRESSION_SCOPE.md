# NAMNS — Structural scope and exact rational expressions (A3/B3)

**Status:** Design candidate building on [quadrant operators](QUADRANT_OPERATORS.md). Both styles share the same grammar. This is an original constructed writing system; no canon or live-app change is implied.

## Core principle

Structure that can be recovered from the grammar is not drawn redundantly. Add visible geometry only when it changes how the reader must parse the expression. Expressions are read down the connected numerical axis. Closed frames remain magnitude fields, cradle quadrants remain operators, and scope occupies a separate lateral channel. Ornament must not imitate these functional marks.

[Precedence comparison](scope-precedence.svg) · [Exact fractions](scope-fractions.svg) · [Nested scope](scope-nested.svg)

## Default interpretation

From strongest to weakest binding:

| Level | Operations | Binding |
| --- | --- | --- |
| 3 | Power, root | Power right-associative; mixed or repeated roots require explicit grouping |
| 2 | Multiplication, division | Left to right |
| 1 | Addition, subtraction | Left to right |
| 0 | Equality, less than, greater than | Only one top-level relation in this prototype |

A grouping mark is necessary only when omission would alter the exact expression tree or make it invalid. Explicit parentheses that preserve the default tree disappear in canonical glyph output. This rule does not use value-based simplification: even numerically equivalent associative rearrangements may encode different trees.

- 2 + 3 × 4 = 14: no grouping mark.
- (2 + 3) × 4 = 20: group the first two fields.
- 24 ÷ 6 ÷ 2 = 2: no grouping mark.
- 24 ÷ (6 ÷ 2) = 8: group the denominator.
- 2^(3^2) needs no mark; (2^3)^2 needs one.
- (-2)^2 needs one to specify a negative base. The source parser rejects ambiguous -2^2; express the negative of a power as 0 − (2^2).

## Lateral scope rail

Use one detached open contour spanning the first through last magnitude fields in the scope. The ends turn inward by the same amount. The rail **does not connect to** a cradle, numeral enclosure, text spine, or another rail. Left is scope depth one; right is depth two. Disjoint scopes at the same depth reuse the same lane. A nested scope remains entirely inside its parent interval; overlapping non-nested scopes are invalid.

Geometry in units U, relative to the numerical axis:

- Left/right lane centerline: x = ±2.72U.
- Inward end returns: 0.25U; terminus x = ±2.47U.
- Extend 0.50U past the outer magnitude boundary of the first/last field in the scope, including all cells for a multi-cell magnitude.
- The common stroke is 0.13U. The rail remains within the nominal 6U envelope (maximum extent 2.785U on either side).
- In the tested narrow profile, nearest rail tip to outer cradle lateral extent has at least 0.19U horizontal clearance. Adjacent disjoint scopes retain at least 0.12U axial clearance with the existing 1.25U inter-field gap.
- Two necessary nesting levels fit the existing width. Deeper scope is intentionally rejected rather than squeezed onto inconsistent lanes; a future wide profile or explicit continuation protocol is needed.
- A group's incoming operator occupies the first field of the group. It applies to the entire group, not just that first magnitude. The internal first term needs no extra incoming operator. At the start of a chain there is no incoming operator at all.

An isolated rail is not decoration. Its position and extent are semantic. The scope channel remains independent of the numerical payload and arithmetic masks.

## Exact fractions

A rational expression is simply an exact division, not an approximation and not a separate class of digits. General precedence already handles an independent ratio on either side of addition, subtraction, and relations. Only non-default numerator/denominator scopes need a rail:

- 1 ÷ 2 + 3 ÷ 4 = 5 ÷ 4: no scope marks.
- 1 ÷ (2 + 3) = 1 ÷ 5: the denominator rail spans 2 and 3.
- (1 ÷ 2) ÷ (3 ÷ 4) = 2 ÷ 3: a rail around the right quotient; the left quotient has default binding.

A mathematically equivalent fraction is not automatically a substitute for the original expression if that changes the intended tree. Dividing by zero is invalid. Equality is an assertion to be evaluated, not a promise of truth.

## Prototype and verification

Run `python3 generate_expression_scope.py` in this directory (Python standard library). The parser builds expression trees from integer literals and defined operators. It emits a linear operand/operator stream plus scope intervals and reconstructs canonical infix notation from that stream to test tree preservation. Both A3 and B3 are rendered with the same stream and scope intervals.

Tests cover 27 tree-preserving reconstruction cases and 54 well-formed SVG expression renders, including multiple cells, negative operands, noncommutative operations, nested scope, precedence and relations; also invalid input, arithmetic domains, scope-depth rejection and analytical clearance checks. Evaluation uses exact rational arithmetic, not floating point. SVG sheets were rasterized for visual inspection. This is not an independent optical decoder, exhaustive collision analysis or production application parser.

Implementation limits: integer literal magnitude at most unsigned 64-bit, 4096-bit rational intermediates, integer exponent magnitude ≤1024, exact rational roots with integer index 1–64. Irrational roots, decimal syntax, variables, implicit multiplication, unary minus on groups, and chained relations are not handled. Redundant parentheses and leading zeros are canonicalized. The proposed default precedence and two-lane geometry are open for review, not an asserted canonical Necron convention.

## Next steps

Review scope geometry first. Then develop an independent typed channel for units, dimensions, accuracy/precision and other semantic metadata. Separately develop symbolic identifiers and algebra. Reserve optional embellishment for a layer whose removal cannot change any decoded meaning, including metadata.
