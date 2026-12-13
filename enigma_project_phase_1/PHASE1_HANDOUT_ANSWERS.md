# Phase 1 Handout — Concise Answers

## Part A — Classical Ciphers

### A1. Caesar

**A1.1** `HELLO` with shift 3 becomes **`KHOOR`**: H→K, E→H, L→O, L→O, O→R.

**A1.2**

```python
def caesar_encrypt(message, shift):
    out = []
    for ch in message:
        if ch.upper() in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            n = ord(ch.upper()) - ord("A")
            out.append(chr((n + shift) % 26 + ord("A")))
        else:
            out.append(ch)
    return "".join(out)
```

A shift of 26 leaves letters unchanged.

**A1.3** There are only 25 useful shifts, so an attacker can try them all.

### A2. Substitution

**A2.1** `HELLO` becomes **`OTSSG`**.

**A2.2**

```python
def substitute(message, cipher_alphabet):
    plain = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if len(cipher_alphabet) != 26 or set(cipher_alphabet) != set(plain):
        raise ValueError("Expected a permutation of A-Z")
    table = dict(zip(plain, cipher_alphabet))
    return "".join(table.get(ch.upper(), ch) for ch in message)

def substitute_decrypt(message, cipher_alphabet):
    plain = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if len(cipher_alphabet) != 26 or set(cipher_alphabet) != set(plain):
        raise ValueError("Expected a permutation of A-Z")
    inverse = dict(zip(cipher_alphabet, plain))
    return "".join(inverse.get(ch.upper(), ch) for ch in message)
```

**A2.3** Repeated-letter patterns and letter frequencies remain, so frequency analysis can help crack it.

### A3. Vigenère

**A3.1** The ciphertext is **`RIJVS`**; decrypting with `KEY` gives `HELLO`.

**A3.2**

```python
def vigenere(message, key, decrypt=False):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    shifts = [ord(c.upper()) - 65 for c in key if c.upper() in alphabet]
    if not shifts:
        raise ValueError("Key must contain A-Z")
    result, j = [], 0
    for ch in message:
        if ch.upper() in alphabet:
            x = ord(ch.upper()) - 65
            k = shifts[j % len(shifts)]
            result.append(chr((x + (-k if decrypt else k)) % 26 + 65))
            j += 1
        else:
            result.append(ch)
    return "".join(result)

def vigenere_encrypt(message, key): return vigenere(message, key)
def vigenere_decrypt(message, key): return vigenere(message, key, True)
```

**A3.3** A repeating key creates repeated shifts. A random, nonrepeating key as long as the message does not.

### A4. Compare

**A4.1** Each position still has only 26 possible Caesar shifts. A longer key changes the sequence of shifts, not the choices at one position.

## Part B — Enigma Mechanics

**B1.1** A→B, B→A, C→D, D→C, E→E.

**B1.2** Reflector B maps A→Y and Y→A.

**B2.1** Rotor I at A: forward(A)=E, forward(B)=K, backward(E)=A.

**B2.2** At window B: wiring[1]=K (10); (10−1) mod 26=9, or **J**.

**B3 stepping:** Start ADU; after keypresses: **ADV, AEW, BFX**. Right advances each time; middle advances when the right or middle rotor was at its notch before the press; left advances when the middle was at its notch.

**B3.1** The middle rotor advances on two consecutive keypresses: first at the right rotor’s notch, then at its own notch.

**B3.2** Enigma uses notch-triggered turnover and middle-rotor double-stepping, not ordinary odometer carry.

**B4.1** The reflector pairs different letters, so Enigma cannot map a letter to itself.

**B4.2** The same starting windows are needed to reproduce the same rotor substitutions in the same order.

## Part C — *The Imitation Game* and History

**C1** Enigma encrypted military messages. The Bombe tested candidate Enigma settings from crib/menu constraints; it did not itself translate messages. [TNMOC: Bombe](https://www.tnmoc.org/bombe)

**C2** A crib provides likely plaintext to constrain settings. Since Enigma never maps a letter to itself, matching plaintext/ciphertext letters rule out an alignment. [TNMOC: Menus and Cribs](https://www.tnmoc.org/bh-16-menus-and-cribs)

**C3** The film foregrounds Turing, but Polish mathematicians Rejewski, Różycki, and Zygalski had made major prewar breakthroughs and shared their work with the Allies in 1939. Turing later developed a Bombe approach for wartime conditions. [TNMOC](https://www.tnmoc.org/bombe) [Bletchley Park](https://bletchleypark.org.uk/wp-content/uploads/record_attachments/1800.pdf)

**C4** Clarke was a Hut 8 cryptanalyst; Welchman led Hut 6 and developed the diagonal board. Analysts, operators, engineers, intelligence staff, and military users all contributed. The film gives less attention to this wider team. [GCHQ: Joan Clarke](https://www.gchq.gov.uk/information/joan-clarke) [Bletchley Park: Welchman](https://bletchleypark.org.uk/wp-content/uploads/record_attachments/1839.pdf)

**C5** Decryption depended on intercepting messages, finding usable settings, and distributing intelligence in time. Messages could be incomplete or outdated, and the Allies had to protect the fact that Enigma was being read. [U.S. Naval History](https://www.history.navy.mil/news-and-events/news/2024/nhm-080624.html)

**C6** Two dramatized elements to fact-check:

1. **Turing builds “Christopher” alone and breaks Enigma immediately.** In reality, the Bombe built on Polish work, Welchman added the diagonal board, and engineers and operators made it work at scale. [TNMOC](https://www.tnmoc.org/bh-6-enter-turing-and-welchman)
2. **Clarke is portrayed mainly through a romance and as an isolated woman.** She did work with Turing in Hut 8, but she was part of a larger cryptanalytic team; the film compresses that work for drama. [GCHQ](https://www.gchq.gov.uk/information/joan-clarke) [English Heritage](https://www.english-heritage.org.uk/visit/blue-plaques/joan-clarke/)

**C7** Both debugging and codebreaking test hypotheses, reject contradictions, and verify surviving solutions against more evidence.

## Part D — Program Design

**D1.1** A mutable list could be changed without updating the plugboard mapping. Return an immutable tuple.

**D1.2** `position` provides validated attribute access; `advance()` performs one controlled state change. Public fields could break invariants.

**D2.1** `EnigmaMachine` coordinates stepping across rotors. A `Rotor` should only manage its own wiring and position.

**D2.2** Rotor window positions change. Wirings, notches, reflector, plugboard, and fixed-A ring settings remain unchanged.

**D2.3** Examples: Plugboard pairs are disjoint and reciprocal; Rotor wiring is a permutation; Reflector is reciprocal with no self-maps; Machine has three distinct rotors. Constructors and validated setters preserve these rules.

## Part E — Implementation and Tests

**E1** Reference outputs: `AAAAA → BDZGO`; `HELLOWORLD → ILBDAAMTAZ`. Also test invalid input, inversion, stepping, nonletters, and round trips.

**E2.1** Encryption advances the first machine. Decryption must start from a fresh machine with the same initial settings.

**E2.2** Matching errors in both directions can still pass a round trip. Known-answer vectors catch shared wiring, order, or stepping errors.

**E3** Expected output: `ILBDAAMTAZ`; final windows: `AAK`.

**E4** Submit four cooperating classes, documented APIs, passing reference vectors and tests, a README, and the written film/history answers with sources.
