seq1 = "MKTAVL"
seq2 = "MKRAIL"

match = 1
mismatch = -1
gap = -1

n = len(seq1)
m = len(seq2)

dp = [[0 for j in range(m+1)] for i in range(n+1)]

for i in range(n+1):
    dp[i][0] = i * gap

for j in range(m+1):
    dp[0][j] = j * gap

for i in range(1, n+1):
    for j in range(1, m+1):
        if seq1[i-1] == seq2[j-1]:
            score = match
        else:
            score = mismatch

        a = dp[i-1][j-1] + score
        b = dp[i-1][j] + gap
        c = dp[i][j-1] + gap

        dp[i][j] = max(a, b, c)

print("Scoring Matrix:")
for row in dp:
    print(row)

i = n
j = m

align1 = ""
align2 = ""

while i > 0 and j > 0:
    if seq1[i-1] == seq2[j-1]:
        score = match
    else:
        score = mismatch

    if dp[i][j] == dp[i-1][j-1] + score:
        align1 = seq1[i-1] + align1
        align2 = seq2[j-1] + align2
        i = i - 1
        j = j - 1
    elif dp[i][j] == dp[i-1][j] + gap:
        align1 = seq1[i-1] + align1
        align2 = "-" + align2
        i = i - 1
    else:
        align1 = "-" + align1
        align2 = seq2[j-1] + align2
        j = j - 1

while i > 0:
    align1 = seq1[i-1] + align1
    align2 = "-" + align2
    i = i - 1

while j > 0:
    align1 = "-" + align1
    align2 = seq2[j-1] + align2
    j = j - 1

print("\nAligned Sequences:")
print(align1)
print(align2)

matches = 0
for k in range(len(align1)):
    if align1[k] == align2[k]:
        matches = matches + 1

similarity = (matches / len(align1)) * 100

print("\nSimilarity Score:", similarity, "%")
