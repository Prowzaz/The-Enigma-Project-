# Enigma Final Project

Completed classroom project for Phase 1 (Enigma) and Phase 2 (Bombe-inspired cryptanalysis).

## Files

- `enigma_project_phase_1/` — Phase 1 implementation, tests, original handout, and answered handout copy.
- `enigma_project_phase_2/` — Phase 2 implementation, tests, synthetic intercepts, original handout, and answered handout copy.

## Run

From `enigma_project_phase_1`:

```bash
python -m doctest -v enigma_starter_simplified.py
python -m unittest -v test_enigma_public_simplified.py
python -m unittest -v test_enigma_student.py
```

From `enigma_project_phase_2`:

```bash
python -m doctest -v bombe_starter_simplified.py
python -m unittest -v test_bombe_public_simplified.py
python -m unittest -v test_bombe_student.py
```

The Phase 2 intercepts are synthetic classroom examples. See each phase README and results report for scope and findings.
