# Finding a word in text: the naive way vs Knuth-Morris-Pratt (KMP).
# KMP never moves backwards in the text: it remembers how much of the pattern still matches.


def naive_search(text, pattern):
    found, steps = [], 0
    for start in range(len(text) - len(pattern) + 1):
        for j in range(len(pattern)):
            steps += 1
            if text[start + j] != pattern[j]:
                break
        else:
            found.append(start)
    return found, steps


def prefix_table(pattern):
    """table[i] = length of the longest proper prefix of pattern[:i+1] that is also its suffix."""
    table, k = [0] * len(pattern), 0
    for i in range(1, len(pattern)):
        while k > 0 and pattern[i] != pattern[k]:
            k = table[k - 1]
        if pattern[i] == pattern[k]:
            k += 1
        table[i] = k
    return table


def kmp_search(text, pattern):
    table, found, k, steps = prefix_table(pattern), [], 0, 0
    for i, ch in enumerate(text):
        while k > 0 and ch != pattern[k]:
            steps += 1
            k = table[k - 1]
        steps += 1
        if ch == pattern[k]:
            k += 1
            if k == len(pattern):
                found.append(i - k + 1)
                k = table[k - 1]
    return found, steps


text = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab" * 20  # 1,000 characters, a worst case
pattern = "aaaaaaaaab"
print("prefix table of", pattern, "->", " ".join(map(str, prefix_table(pattern))))
n_found, n_steps = naive_search(text, pattern)
k_found, k_steps = kmp_search(text, pattern)
print(f"naive: {len(n_found)} matches, {n_steps} character comparisons")
print(f"KMP:   {len(k_found)} matches, {k_steps} character comparisons")
print("same matches:", str(n_found == k_found).lower(), "| first three at", " ".join(map(str, k_found[:3])))
