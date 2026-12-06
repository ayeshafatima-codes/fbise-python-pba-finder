# FBISE Python PBA Practice & Weakness Finder

A free, curriculum-aligned educational web application designed for **FBISE Class XII Computer Science** students preparing for the Practical Based Assessment (PBA).

## Purpose

Many students can memorise Python programs but still struggle to:
- Predict the output of unfamiliar code
- Trace loops and conditions
- Work confidently with lists and file handling
- Debug errors
- Apply concepts to practical problems

This application helps students practise these skills and receive honest feedback about which topics need more attention.

## Official Curriculum Alignment

All content is based on the official FBISE document:

**Final Computer Science PBA HSSC2024-27.pdf**  
Composite Practical-Based Assessment Framework  
Inclusive Scheme of Studies 2024 (Revised Version-I)  
Applicable from First Annual Examination 2027 & onwards

### Key Official Practical Areas Covered
- Variables, operators and input/output
- Sequence, selection and repetition
- Functions and problem decomposition
- Lists and list algorithms
- File handling
- Turtle graphics and libraries
- Debugging techniques
- Searching (Linear / Binary) and Sorting (Bubble / Insertion)
- Flowcharts and Pseudocode
- Boolean logic, truth tables and Karnaugh maps
- Data visualisation
- Prototype / MVP design and data collection strategies

**Important:** All questions in this application are **original practice questions**. They are written to match the style, difficulty and learning outcomes of the official PBA. They are **not** official FBISE examination questions.

## Features

- **Learning Mode** – Short explanations, examples and common mistakes for each topic
- **Practice Mode** – Filter by topic and difficulty, answer one question at a time
- **Weakness Finder** – Evidence-based diagnosis (Needs Improvement / Preliminary / Not Assessed)
- **Revision Mode** – Revisit questions you marked as incorrect or “Needs Practice”
- Clean, modern, mobile-friendly interface
- No login, no database, no cost

## Project Structure

```
fbise-python-pba-finder/
├── app.py                 # Main Streamlit application
├── questions.py           # Question bank (45+ original practice questions)
├── learning_content.py    # Topic explanations and examples
├── diagnostics.py         # Scoring and weakness detection logic
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run Locally

1. Clone or download this repository
2. Create a virtual environment (recommended)
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
streamlit run app.py
```

5. Open the URL shown in the terminal (usually http://localhost:8501)

## Deployment (Free)

You can deploy this application for free on **Streamlit Community Cloud**:

1. Push the repository to GitHub
2. Go to https://share.streamlit.io
3. Connect your GitHub account and select this repository
4. Set the main file path to `app.py`
5. Deploy

## Educational Design Principles

- Understanding over memorisation
- Official curriculum alignment
- Explanations over answer revelation alone
- Honest assessment (attempt counts are always shown)
- Clear separation between objective scoring and self-assessment
- Temporary session data only

## Limitations (Version 1)

- Results are stored only in the current browser session
- No user accounts or long-term progress tracking
- No automatic code execution or AI grading of free-form answers
- Self-assessment is used for written/code answers

## Author & Purpose

Built as an educational tool to support FBISE students.  
Feedback from teachers and students is welcome for future improvements.

---

**Never claim that using this application guarantees higher examination marks.**  
Real improvement comes from consistent practice and understanding.
