import streamlit as st
import pandas as pd
from alignment_algorithm import needleman_wunsch, get_alignment_details

st.set_page_config(page_title="Global Sequence Alignment", layout="wide")

# Title and description
st.title("🧬 Global Sequence Alignment Tool")
st.markdown("""
This application performs global sequence alignment using the **Needleman-Wunsch algorithm**.
It's commonly used in bioinformatics to align DNA, RNA, or protein sequences.
""")

# Sidebar for parameters
st.sidebar.header("⚙️ Configuration")
match_score = st.sidebar.slider("Match Score", min_value=0, max_value=10, value=1, step=1)
mismatch_penalty = st.sidebar.slider("Mismatch Penalty", min_value=-10, max_value=0, value=-1, step=1)
gap_penalty = st.sidebar.slider("Gap Penalty", min_value=-10, max_value=0, value=-1, step=1)

# Main content
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sequence 1")
    seq1_input = st.text_area(
        "Enter first sequence (DNA/RNA/Protein):",
        placeholder="e.g., AGCTAG",
        height=100,
        key="seq1"
    )
    seq1 = seq1_input.strip().upper()

with col2:
    st.subheader("Sequence 2")
    seq2_input = st.text_area(
        "Enter second sequence (DNA/RNA/Protein):",
        placeholder="e.g., AGCATAG",
        height=100,
        key="seq2"
    )
    seq2 = seq2_input.strip().upper()

# Validate input
if seq1 and seq2:
    # Calculate alignment
    alignment_score = needleman_wunsch(seq1, seq2, match_score, mismatch_penalty, gap_penalty)
    
    # Display results
    st.success("✅ Alignment Calculated!")
    
    col_result1, col_result2, col_result3 = st.columns(3)
    with col_result1:
        st.metric("Alignment Score", alignment_score)
    with col_result2:
        st.metric("Seq 1 Length", len(seq1))
    with col_result3:
        st.metric("Seq 2 Length", len(seq2))
    
    # Display detailed alignment information
    with st.expander("📊 Alignment Details", expanded=True):
        details = get_alignment_details(seq1, seq2, match_score, mismatch_penalty, gap_penalty)
        
        # Display scoring matrix
        st.subheader("Scoring Matrix")
        df_matrix = pd.DataFrame(details["matrix"])
        st.dataframe(df_matrix, use_container_width=True)
        
        # Display comparison
        st.subheader("Sequence Comparison")
        comparison_data = {
            "Metric": ["Length", "Matches", "Mismatches", "Gaps"],
            "Value": [
                f"Seq1: {len(seq1)}, Seq2: {len(seq2)}",
                details["matches"],
                details["mismatches"],
                details["gaps"]
            ]
        }
        st.dataframe(pd.DataFrame(comparison_data), use_container_width=True)
    
    # Download results
    st.download_button(
        label="📥 Download Results as Text",
        data=f"""Global Sequence Alignment Results
================================

Sequence 1: {seq1}
Sequence 2: {seq2}

Alignment Score: {alignment_score}
Match Score: {match_score}
Mismatch Penalty: {mismatch_penalty}
Gap Penalty: {gap_penalty}

Sequence Details:
- Seq 1 Length: {len(seq1)}
- Seq 2 Length: {len(seq2)}
- Matches: {details['matches']}
- Mismatches: {details['mismatches']}
""",
        file_name="alignment_results.txt",
        mime="text/plain"
    )

elif seq1 or seq2:
    st.warning("⚠️ Please enter both sequences to perform alignment")

else:
    st.info("📝 Enter two sequences above to begin alignment")

# Footer
st.divider()
st.markdown("""
---
**About Needleman-Wunsch Algorithm:**
- Dynamic programming algorithm for optimal global sequence alignment
- Guarantees the best alignment across the entire length of both sequences
- Commonly used in bioinformatics for DNA, RNA, and protein sequence analysis
- Time Complexity: O(m × n) where m and n are sequence lengths

**Made with ❤️ using Streamlit**
""")
