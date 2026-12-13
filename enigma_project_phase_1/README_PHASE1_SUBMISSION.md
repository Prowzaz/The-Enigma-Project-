# Phase 1 hand-in notes

Run `python enigma.py` for the command-line simulator. The implementation uses the historical I–II–III rotor wirings and Reflector B; all ring settings are fixed at A. It supports up to ten disjoint plugboard pairs and ignores nonletters without stepping.

Checks: `python -m doctest -v enigma_starter_simplified.py`, `python -m unittest -v test_enigma_public_simplified.py`, and `python -m unittest -v test_enigma_student.py`.

Limitations: simplified text-only classroom model; no adjustable rings, GUI, network protocol, or cryptanalysis included in Phase 1. The film/history reflection questions remain a written research task requiring cited reliable sources.
