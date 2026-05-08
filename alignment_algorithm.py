def needleman_wunsch(seq1, seq2, match_score=1, mismatch_penalty=-1, gap_penalty=-1):
    """
    Performs global sequence alignment using the Needleman-Wunsch algorithm.
    
    Args:
        seq1: First sequence (string)
        seq2: Second sequence (string)
        match_score: Score for matching characters (default: 1)
        mismatch_penalty: Penalty for mismatching characters (default: -1)
        gap_penalty: Penalty for gaps (default: -1)
    
    Returns:
        The optimal alignment score (int)
    """
    m, n = len(seq1), len(seq2)

    # Initialize scoring matrix
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Initialize first row and column
    for i in range(1, m + 1):
        dp[i][0] = dp[i-1][0] + gap_penalty
    for j in range(1, n + 1):
        dp[0][j] = dp[0][j-1] + gap_penalty

    # Fill the scoring matrix
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            match = dp[i-1][j-1] + (match_score if seq1[i-1] == seq2[j-1] else mismatch_penalty)
            delete = dp[i-1][j] + gap_penalty
            insert = dp[i][j-1] + gap_penalty
            dp[i][j] = max(match, delete, insert)

    return dp[m][n]


def get_alignment_details(seq1, seq2, match_score=1, mismatch_penalty=-1, gap_penalty=-1):
    """
    Computes detailed alignment information including the scoring matrix.
    
    Args:
        seq1: First sequence (string)
        seq2: Second sequence (string)
        match_score: Score for matching characters (default: 1)
        mismatch_penalty: Penalty for mismatching characters (default: -1)
        gap_penalty: Penalty for gaps (default: -1)
    
    Returns:
        Dictionary containing matrix, matches, mismatches, and gaps
    """
    m, n = len(seq1), len(seq2)

    # Initialize scoring matrix
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Initialize first row and column
    for i in range(1, m + 1):
        dp[i][0] = dp[i-1][0] + gap_penalty
    for j in range(1, n + 1):
        dp[0][j] = dp[0][j-1] + gap_penalty

    # Fill the scoring matrix
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            match = dp[i-1][j-1] + (match_score if seq1[i-1] == seq2[j-1] else mismatch_penalty)
            delete = dp[i-1][j] + gap_penalty
            insert = dp[i][j-1] + gap_penalty
            dp[i][j] = max(match, delete, insert)

    # Calculate statistics
    matches = sum(1 for i in range(min(len(seq1), len(seq2))) if seq1[i] == seq2[i])
    mismatches = min(len(seq1), len(seq2)) - matches
    gaps = abs(len(seq1) - len(seq2))

    return {
        "matrix": dp,
        "matches": matches,
        "mismatches": mismatches,
        "gaps": gaps,
        "score": dp[m][n]
    }
