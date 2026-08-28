def rabin_karp(text, pattern):
    n = len(text)
    m = len(pattern)

    if m > n:
        return

    base = 256
    prime = 101

    pattern_hash = 0
    text_hash = 0
    h = 1

    # Calculate base^(m-1) % prime
    for _ in range(m - 1):
        h = (h * base) % prime

    # Calculate initial hash values
    for i in range(m):
        pattern_hash = (base * pattern_hash + ord(pattern[i])) % prime
        text_hash = (base * text_hash + ord(text[i])) % prime

    # Slide the pattern over the text
    for i in range(n - m + 1):

        # Hashes match
        if pattern_hash == text_hash:

            # Check characters to avoid collision
            if text[i:i + m] == pattern:
                print("Pattern found at index:", i)

        # Calculate next window hash
        if i < n - m:
            text_hash = (
                base * (text_hash - ord(text[i]) * h)
                + ord(text[i + m])
            ) % prime

            if text_hash < 0:
                text_hash += prime


text = "ABABDABACDABABCABAB"
pattern = "ABABCABAB"

rabin_karp(text, pattern)