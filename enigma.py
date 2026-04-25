"""
Codingame — Encryption/Decryption of Enigma Machine
https://www.codingame.com/training/easy/enigma-machine

Two cryptographic primitives demonstrated:
  1. Substitution — three rotors, each with its own 26-letter wiring table
  2. Permutation  — Caesar-like shift applied before each rotor lookup

Input:
  Line 1 — "ENCODE" or "DECODE"
  Line 2 — three rotor start positions (space-separated integers, 0-based)
  Line 3 — message (uppercase A-Z only)

Rotor advancement rule (same for both operations):
  - After every character: right rotor (R3) increments by 1
  - When R3 wraps past 25 → middle rotor (R2) increments
  - When R2 wraps past 25 → left rotor  (R1) increments
"""

# Standard Enigma rotor wirings (I, II, III)
ROTORS = [
    "EKMFLGDQVZNTOWYHXUSPAIBRCJ",   # Rotor I
    "AJDKSIRUXBLHWTMCQGZNPYFVOE",   # Rotor II
    "BDFHJLCPRTXVZNYEIWGAKMUSQO",   # Rotor III
]

# Pre-compute reverse wiring tables for fast decode lookups
# REVERSE[i][c] = position j such that ROTORS[i][j] == chr(c + 65)
REVERSE = []
for rotor in ROTORS:
    rev = [0] * 26
    for j, ch in enumerate(rotor):
        rev[ord(ch) - 65] = j
    REVERSE.append(rev)


def encode_char(idx: int, r1: int, r2: int, r3: int) -> int:
    """Pass one character index through the three rotors (left-to-right: R3→R2→R1)."""
    # Rotor III (rightmost): shift then substitute
    idx = ROTORS[2][(idx + r3) % 26]
    idx = ord(idx) - 65

    # Rotor II (middle): shift then substitute
    idx = ROTORS[1][(idx + r2) % 26]
    idx = ord(idx) - 65

    # Rotor I (leftmost): shift then substitute
    idx = ROTORS[0][(idx + r1) % 26]
    idx = ord(idx) - 65

    return idx


def decode_char(idx: int, r1: int, r2: int, r3: int) -> int:
    """Reverse of encode_char: undo rotors in reverse order (R1→R2→R3)."""
    # Undo Rotor I: reverse substitute then un-shift
    idx = (REVERSE[0][idx] - r1 + 26) % 26

    # Undo Rotor II
    idx = (REVERSE[1][idx] - r2 + 26) % 26

    # Undo Rotor III
    idx = (REVERSE[2][idx] - r3 + 26) % 26

    return idx


def advance(r1: int, r2: int, r3: int) -> tuple:
    """Advance rotor positions: R3 every char, R2 on R3 overflow, R1 on R2 overflow."""
    r3 += 1
    if r3 == 26:
        r3 = 0
        r2 += 1
        if r2 == 26:
            r2 = 0
            r1 = (r1 + 1) % 26
    return r1, r2, r3


# ── Main ──────────────────────────────────────────────────────────────────────
operation = input().strip()          # "ENCODE" or "DECODE"
r1, r2, r3 = map(int, input().split())
message = input().strip()

transform = encode_char if operation == "ENCODE" else decode_char

result = []
for ch in message:
    idx = ord(ch) - 65
    idx = transform(idx, r1, r2, r3)
    result.append(chr(idx + 65))
    r1, r2, r3 = advance(r1, r2, r3)

print("".join(result))
