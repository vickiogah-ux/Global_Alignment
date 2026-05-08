def needleman_wunsch(seq1, seq2, match_score=1, mismatch_penalty=-1, gap_penalty=-1):
    m, n = len(seq1), len(seq2)

    # Initialize scoring matrix
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        dp[i][0] = dp[i-1][0] + gap_penalty
    for j in range(1, n + 1):
        dp[0][j] = dp[0][j-1] + gap_penalty

    # Fill matrix
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            match = dp[i-1][j-1] + (match_score if seq1[i-1] == seq2[j-1] else mismatch_penalty)
            delete = dp[i-1][j] + gap_penalty
            insert = dp[i][j-1] + gap_penalty
            dp[i][j] = max(match, delete, insert)

    return dp[m][n]


seq1 = input("Enter sequence 1: ").strip().upper()
seq2 = input("Enter sequence 2: ").strip().upper()

score = needleman_wunsch(seq1, seq2)

print(f"\nGlobal Alignment Score: {score}")
