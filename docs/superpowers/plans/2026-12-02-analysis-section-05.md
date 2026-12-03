# Section 05 implementation plan

## Intent and scope

Add the six Section 05 exercise types to the current Analysis catalogue with the
matrix's three levels, exact complete answers, staged solutions, local preview
parity, and focused UI/backend coverage. Keep the existing derivative topic,
generator versions, answer contracts, and permanent codes stable. Do not change
other sections, worker limits, shared CI, or publication state.

## Approach and trade-offs

- Reuse registered AM1/40 difference-quotient providers, AM1/41 derivative-rule
  providers, the AM1/44 differential provider, and AM1/41 logarithmic
  differentiation where their task already matches the matrix. This preserves
  their permanent codes and avoids duplicate mathematics.
- Add narrowly scoped, versioned providers for the piecewise derivative,
  standalone higher derivatives, implicit and parametric derivatives, inverse
  differential condition, and a certified linear remainder. Extending an old
  provider would change its replay contract; adding a new version keeps old
  codes stable.
- Use exact expression/ordered-answer contracts and the existing solution
  reveal/visual system. A symbolic picture is omitted where it adds no
  information; curves and tangent/approximation views are added where they
  clarify the requested derivative.

## Ordered work

1. Implement 05.01 and test the difference quotient, domains, one-sided join
   conditions, complete answer, reveal, replay, and code immutability.
2. Implement 05.02 by reusing the matching versions; register only a new single
   table-rule version if no existing explicit derivative fits Level 1.
3. Implement 05.03 higher derivatives and verify each formula by independent
   differentiation for the bounded parameter family.
4. Implement 05.04 with regularity and branch checks; verify the implicit
   identity and the derivative independently.
5. Implement 05.05 with the first/second parametric derivative formulas and the
   complete set of parameters at a repeated point.
6. Implement 05.06 with the existing differential, an inverse increment
   condition, and a Taylor remainder bound valid on the stated interval.
7. Append the Section 05 block to backend/preview/frontend selection in matrix
   order. Keep the sidebar free of a “Mixed practice” subtopic.
8. Run preview and signed-in local flows, golden/replay/immutability checks,
   the full local suite, mobile/desktop review, and all required local gates.
   Rebase on latest origin/main, preserving Section 04 before Section 05.

## Acceptance evidence

Each type gets a focused test written before its implementation. Check all
three levels, equivalent and wrong/incomplete/invalid answers, deterministic
replay, frozen existing codes, staged solution privacy, preview/catalogue
parity, and applicable visuals. Final evidence records exact counts and skips.

## Review focus

- Derivative definitions use a two-sided limit at interior points and one-sided
  limits at piecewise joins; continuity alone is insufficient for
  differentiability.
- Implicit derivatives require a nonzero partial with respect to the dependent
  variable on the stated branch. Parametric division requires `dx/dt != 0`.
- The second parametric derivative is `(d/dt)(dy/dx)/(dx/dt)`.
- A linear approximation's error bound uses a second-derivative maximum over
  the entire stated segment, not a local sample.
- New answer variables stay within existing parser contracts. Hidden answers,
  solution steps, and generated parameter data remain behind the reveal flow.
- Shared visual files overlap stale draft PR #319 and Section 04; inspect before
  editing and preserve all already merged Section 04/05 blocks during rebase.
