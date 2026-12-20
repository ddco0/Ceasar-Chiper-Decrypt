#!/usr/bin/env python3
"""
Caesar Cipher Decryptor
- Decrypt with a known shift
- Brute-force all 26 shifts
- Auto-detect the most likely shift using chi-squared frequency analysis

Usage:
    python caesar_decrypt.py "Wkh txlfn eurzq ira"            # auto-detect + show all
    python caesar_decrypt.py "Wkh txlfn eurzq ira" -s 3       # known shift
    python caesar_decrypt.py -f cipher.txt                    # read from file
    python caesar_decrypt.py "..." --top 5                    # show 5 best guesses
"""

import argparse
import sys

# Expected English letter frequencies (A-Z), in percent
ENGLISH_FREQ = [
    8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966, 0.153,
    0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987, 6.327, 9.056,
    2.758, 0.978, 2.360, 0.150, 1.974, 0.074,
]


def decrypt(text: str, shift: int) -> str:
    """Shift every letter back by `shift`, preserving case and non-letters."""
    out = []
    for ch in text:
        if "a" <= ch <= "z":
            out.append(chr((ord(ch) - ord("a") - shift) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            out.append(chr((ord(ch) - ord("A") - shift) % 26 + ord("A")))
        else:
            out.append(ch)
    return "".join(out)


def chi_squared(text: str) -> float:
    """Lower score = closer to English letter distribution."""
    counts = [0] * 26
    total = 0
    for ch in text.lower():
        if "a" <= ch <= "z":
            counts[ord(ch) - ord("a")] += 1
            total += 1
    if total == 0:
        return float("inf")
    score = 0.0
    for i in range(26):
        expected = total * ENGLISH_FREQ[i] / 100
        score += (counts[i] - expected) ** 2 / expected
    return score


def brute_force(text: str):
    """Return [(shift, plaintext, score)] for all 26 shifts, best first."""
    results = []
    for shift in range(26):
        plain = decrypt(text, shift)
        results.append((shift, plain, chi_squared(plain)))
    return sorted(results, key=lambda r: r[2])


def main():
    p = argparse.ArgumentParser(description="Decrypt a Caesar cipher.")
    p.add_argument("text", nargs="?", help="Ciphertext (or use -f / stdin)")
    p.add_argument("-f", "--file", help="Read ciphertext from a file")
    p.add_argument("-s", "--shift", type=int, help="Known shift (skip analysis)")
    p.add_argument("--top", type=int, default=26, help="How many candidates to list")
    args = p.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
    elif args.text is not None:
        text = args.text
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        text = input("Ciphertext: ")

    if args.shift is not None:
        print(decrypt(text, args.shift % 26))
        return

    results = brute_force(text)
    best_shift, best_plain, _ = results[0]
    print(f"[+] Most likely shift: {best_shift} (ROT{best_shift})")
    print(f"[+] Plaintext: {best_plain}\n")
    print("All candidates (best first):")
    for shift, plain, score in results[: args.top]:
        print(f"  shift {shift:2d} | score {score:9.2f} | {plain}")


if __name__ == "__main__":
    main()
