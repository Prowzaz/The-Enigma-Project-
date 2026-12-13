# Phase 2 results

All intercepts are synthetic classroom data. Rings are fixed at A.

## Intercept A: no plugboard

- Crib: `WETTERVORHERSAGE`; rotor order I–II–III; plugboard disabled.
- No-self-encryption alignment offsets: 0, 2, 3, 4, 7, 8, 11, 13.
- Exhaustive search of all 17,576 initial windows found one match: `MCK` at offset 0.
- Full decryption: `WETTERVORHERSAGEFOLGTAMMORGEN`.

## Intercept B: guided unknown plugboard

- Valid offsets: 0, 2, 3, 7, 8, 9, 10, 12, 13. Given offset 0.
- Menu degrees: E=5, R=4, A=3, T=3, F/O/P/W=2, remaining letters=1. Test letter: E.
- Among windows AAA, PRA, ZZZ and all 26 partners for E, one partial stop survived: window PRA, hypothesis S(E)=N.
- Inferred pairs: `AT`, `EN`, `RS`; inferred fixed letters: B, C, F, H, L, O, U. Three menu edges remain unresolved. This is a partial stop, not a complete key.
- CandidateChecker requires a complete proposed plugboard. The partial stop alone does not establish a verified full key; a complete hypothesis must be supplied and checked against the crib and full plaintext.

Checks: the starter doctests, 8 provided public tests, and 3 added student tests pass.
