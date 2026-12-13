# Phase 2 Handout — Concise Answers

## Part A — From Encryption to Cryptanalysis

**A1.1** A candidate plaintext is only a hypothesis. Many wrong keys can produce readable fragments, especially with short text.

**A1.2** Return every match so the search is complete within its stated domain and does not hide alternate valid keys.

**A2.1** Valid offsets: **0 and 2**.

**A2.2** No. It only avoids the no-self-encryption contradiction; other keys or plaintexts may still fit.

**A2.3** Normalize to A–Z, then test each offset and reject any aligned equal letters. If the crib is longer than the ciphertext, return `[]`.

**A3.1** Edges: `A—C (0)`, `B—D (1)`, `B—E (2)`, `A—E (3)`. Position matters because the rotor substitution changes at every keypress.

**A3.2** A repeated letter creates more constraints and may connect more menu edges, allowing contradictions to eliminate guesses sooner.

**A3.3** Count each endpoint’s incident edges. Choose the letter with the highest degree; break ties alphabetically.

## Part B — Search Without a Plugboard

**B1.1** A one- or two-letter crib gives very few constraints, so many settings may match by chance.

**B1.2** Each trial must start at the candidate initial windows. Rotor state advances during processing, so reusing a machine contaminates later trials.

**B2.1** Valid offsets for Intercept A: **0, 2, 3, 4, 7, 8, 11, 13**.

**B2.2** At offset 0, the only matching windows are **MCK** (order I–II–III).

**B2.3** Searching all valid offsets adds no candidates: **MCK at offset 0** remains the only match.

**B2.4** Full plaintext: **`WETTERVORHERSAGEFOLGTAMMORGEN`**. It begins with the crib at offset 0 and is consistent with re-encryption using the recovered settings.

**B3.1** Unknown order gives `3! × 26³ = 105,456` order/window combinations.

**B3.2** A two-letter crib provides only two character constraints, so unrelated settings can match it.

**B3.3** There are 17,576 trials for the known order (105,456 if order is unknown). Reuse one machine per trial and process only through the crib end; constructing one machine per character adds overhead without changing the search space. Record elapsed time on the machine used.

## Part C — Unknown Plugboard

**C2.1** Reject the hypothesis: S(B) cannot equal both Q and B.

**C2.2** The plugboard is reciprocal, so every swap `S(E)=N` requires `S(N)=E`.

**C2.3** No. A deduction constrains only part of the plugboard; other letters and menu edges may remain unresolved.

**C3.1** Highest-degree letter: **E**, degree **5**.

**C3.2** E may be unplugged, meaning `S(E)=E`; test this fixed-point case along with all partner guesses.

**C3.3** Install each assignment in both directions. Reject conflicting mappings or more than ten nontrivial pairs; repeat propagation until no assignments change.

**C3.4** One partial stop survived:

- Windows: **PRA**; hypothesis: `S(E)=N`
- Pairs: **AT, EN, RS**
- Fixed letters: **B, C, F, H, L, O, U**
- Checked edges: **13**; unresolved edges: **3**

This is not a full key because some constraints and plugboard letters remain undetermined.

## Part D — Candidate Checking

**D1.1** Use a fresh machine with valid rotor order, starting windows, and a complete valid plugboard; decrypt from the start and compare the crib slice at the specified offset.

**D1.2** Yes. A wrong key can match a short crib by chance. Check more ciphertext and inspect whether the full plaintext is coherent.

**D1.3** The inferred pairs are only a partial stop. Treating them as a complete hypothesis does not establish the correct plaintext; verify with CandidateChecker and report the returned plaintext honestly.

## Part E — Engineering and Tests

**E1** Reuse Phase 1 for machine construction and processing. Keep menu edges immutable, expose safe read-only data, and avoid mutable global search results.

**E2** Implement alignment filtering, menu degrees, exhaustive no-plugboard search, rotor-core tables, reciprocal propagation, guided stops, then full-key checking and reporting.

**E3** Run:

```text
python -m doctest -v bombe_starter_simplified.py
python -m unittest -v test_bombe_public_simplified.py
python -m unittest -v test_bombe_student.py
```

Add tests for an invalid crib, contradictory plugboard constraints, and a false-positive or nonunique candidate. Never alter public expected results.

**Historical note:** Both intercepts are synthetic classroom examples, not WWII messages.
