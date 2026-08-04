import time
import random
import string

def naive_search(text, pattern):
    n, m = len(text), len(pattern)
    matches = []
    comparisons = 0

    for i in range(n - m + 1):
        j = 0
        while j < m:
            comparisons += 1
            if text[i + j] != pattern[j]:
                break
            j += 1

        if j == m:
            matches.append(i)

    return matches, comparisons


def compute_lps(pattern):
    m = len(pattern)
    lps = [0] * m
    length = 0
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1

    return lps


def kmp_search(text, pattern):
    n, m = len(text), len(pattern)
    lps = compute_lps(pattern)

    matches = []
    comparisons = 0

    i = 0
    j = 0

    while i < n:
        comparisons += 1

        if pattern[j] == text[i]:
            i += 1
            j += 1

            if j == m:
                matches.append(i - j)
                j = lps[j - 1]

        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return matches, comparisons


def rabin_karp(text, pattern, q=101):
    n, m = len(text), len(pattern)

    d = 256
    h = pow(d, m - 1, q)

    pattern_hash = 0
    text_hash = 0

    matches = []
    comparisons = 0

    for i in range(m):
        pattern_hash = (d * pattern_hash + ord(pattern[i])) % q
        text_hash = (d * text_hash + ord(text[i])) % q

    for start in range(n - m + 1):

        if pattern_hash == text_hash:
            for k in range(m):
                comparisons += 1
                if text[start + k] != pattern[k]:
                    break
            else:
                matches.append(start)

        if start < n - m:
            text_hash = (
                d * (text_hash - ord(text[start]) * h)
                + ord(text[start + m])
            ) % q

            if text_hash < 0:
                text_hash += q

    return matches, comparisons


# ---------------- MAIN PROGRAM ---------------- #

text = "AABAACAADAABAABA"
pattern = "AABA"

print("Text :", text)
print("Pattern :", pattern)

naive_result, naive_cmp = naive_search(text, pattern)
kmp_result, kmp_cmp = kmp_search(text, pattern)
rk_result, rk_cmp = rabin_karp(text, pattern)

print("\nNaive Search")
print("Matches :", naive_result)
print("Comparisons :", naive_cmp)

print("\nKMP Search")
print("Matches :", kmp_result)
print("Comparisons :", kmp_cmp)

print("\nRabin-Karp Search")
print("Matches :", rk_result)
print("Comparisons :", rk_cmp)


# ---------------- PERFORMANCE TEST ---------------- #

large_text = ''.join(random.choices("ABCD", k=10000))

patterns = [
    "AB",
    "ABCD",
    "ABCDAB",
    "ABCDABCD"
]

print("\nComparison Table")
print("{:>12} {:>10} {:>10} {:>10}".format(
    "Pattern", "Naive", "KMP", "RK"))

print("-" * 50)

for p in patterns:

    _, c1 = naive_search(large_text, p)
    _, c2 = kmp_search(large_text, p)
    _, c3 = rabin_karp(large_text, p)

    print("{:>12} {:>10} {:>10} {:>10}".format(
        p, c1, c2, c3))