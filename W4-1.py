# RC4 Stream Cipher - Custom State Size (N=10)
# S = [0..9], K = [2, 4, 1, 7]

def ksa(S, K):
    """Key Scheduling Algorithm: permutes S using key K cyclically."""
    n = len(S)
    j = 0
    for i in range(n):
        j = (j + S[i] + K[i % len(K)]) % n
        S[i], S[j] = S[j], S[i]
    return S


def prga(S, num_bytes):
    """Pseudo-Random Generation Algorithm: generates keystream bytes."""
    n = len(S)
    S = S[:]  # work on a copy so original S is not modified
    i = 0
    j = 0
    keystream = []
    for _ in range(num_bytes):
        i = (i + 1) % n
        j = (j + S[i]) % n
        S[i], S[j] = S[j], S[i]
        t = (S[i] + S[j]) % n
        keystream.append(S[t])
        print(f"  i={i}, j={j}, t=(S[i]+S[j]) mod {n}={t}, keystream byte = {S[t]}")
    return keystream


def main():
    N = 10
    S_init = list(range(N))   # [0, 1, 2, ..., 9]
    K      = [2, 4, 1, 7]
    NUM    = 10               # number of keystream bytes to generate

    print("=" * 50)
    print("RC4 Stream Cipher  |  State size N =", N)
    print("=" * 50)

    print("\n[1] Initial S:")
    print("   ", S_init)

    # KSA – pass a copy so S_init stays unchanged for display
    S_after_ksa = ksa(S_init[:], K)

    print("\n[2] Final S after KSA:")
    print("   ", S_after_ksa)

    # PRGA
    print(f"\n[3] Generating {NUM} keystream values (step by step):")
    keystream = prga(S_after_ksa, NUM)

    print("\n[4] Final keystream list:")
    print("   ", keystream)
    print("=" * 50)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------
# Brief Explanation
# ---------------------------------------------------------------
# RC4 is a symmetric stream cipher that operates in two phases:
#
# 1. Key Scheduling Algorithm (KSA)
#    - Starts with an identity permutation S = [0, 1, ..., N-1].
#    - Iterates N times; at each step j is updated as:
#        j = (j + S[i] + K[i mod len(K)]) mod N
#      then S[i] and S[j] are swapped.
#    - This scrambles S based on the secret key K.
#
# 2. Pseudo-Random Generation Algorithm (PRGA)
#    - Maintains counters i = 0, j = 0.
#    - Each step:
#        i = (i + 1) mod N
#        j = (j + S[i]) mod N
#        swap S[i] and S[j]
#        t = (S[i] + S[j]) mod N
#        output S[t]  <- one keystream byte
#
# Here N=10 (standard RC4 uses N=256), so all arithmetic is mod 10
# and keystream values are integers in [0..9].
# ---------------------------------------------------------------
