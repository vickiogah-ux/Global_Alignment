# 🧬 Global Sequence Alignment Tool

A web-based GUI application for performing global sequence alignment using the Needleman-Wunsch algorithm. Perfect for DNA, RNA, and protein sequence analysis in bioinformatics.

## Features

- 🎨 **Interactive Web UI** - Built with Streamlit for an intuitive user experience
- 🧬 **Needleman-Wunsch Algorithm** - Optimal global sequence alignment
- ⚙️ **Configurable Parameters** - Adjust match scores, mismatch penalties, and gap penalties
- 📊 **Detailed Results** - View scoring matrix and alignment statistics
- 📥 **Export Results** - Download alignment results as text files
- 🚀 **Render-Ready** - Easily deployable on Render.com

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Local Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/global-alignment.git
cd global-alignment
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run Locally
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### How to Use

1. **Enter Sequences**: Input two sequences (DNA, RNA, or protein)
2. **Adjust Parameters** (optional):
   - Match Score: Points awarded for matching characters
   - Mismatch Penalty: Points deducted for mismatches
   - Gap Penalty: Points deducted for gaps
3. **View Results**: See the alignment score, matrix, and statistics
4. **Download**: Export results as a text file

## Deployment on Render

### Steps to Deploy

1. **Push to GitHub**:
```bash
git add .
git commit -m "Add global alignment GUI"
git push origin main
```

2. **Create Render Account**:
   - Visit [render.com](https://render.com)
   - Sign up with your GitHub account

3. **Create New Web Service**:
   - Click "New +"
   - Select "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: `global-alignment`
     - **Runtime**: `Python 3`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `streamlit run app.py --server.port=10000 --server.headless=true`

4. **Deploy**:
   - Click "Create Web Service"
   - Wait for build to complete (~2-5 minutes)
   - Your app will be live at `https://global-alignment-xxx.onrender.com`

## Algorithm Details

### Needleman-Wunsch Algorithm
- **Type**: Dynamic Programming
- **Application**: Global sequence alignment
- **Time Complexity**: O(m × n) where m and n are sequence lengths
- **Space Complexity**: O(m × n)
- **Use Case**: Finding the best alignment across entire sequences

### How It Works
1. Initializes a scoring matrix with gap penalties
2. Fills matrix using dynamic programming recurrence relation
3. Each cell contains the optimal score up to that point
4. Returns the score at the bottom-right cell

## Project Structure

```
global-alignment/
├── app.py                      # Main Streamlit application
├── alignment_algorithm.py       # Needleman-Wunsch implementation
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── .gitignore                  # Git ignore file
└── .streamlit/
    └── config.toml             # Streamlit configuration (optional)
```

## Technologies Used

- **Streamlit**: Web framework for data applications
- **Pandas**: Data manipulation and display
- **Python 3**: Core programming language

## Example

### Input
- Sequence 1: `AGCTAG`
- Sequence 2: `AGCATAG`
- Match Score: `1`
- Mismatch Penalty: `-1`
- Gap Penalty: `-1`

### Output
- Alignment Score: `4`
- Scoring Matrix: (Displayed in UI)
- Statistics: Matches, Mismatches, Gaps

## Contributing

Feel free to fork this repository and submit pull requests for any improvements!

## License

MIT License - feel free to use this project for educational and commercial purposes.

## Author

Created for CSC 442 - Bioinformatics

## Support

For issues or questions, please open an issue on GitHub.

---

**Made with ❤️ using Python and Streamlit**
