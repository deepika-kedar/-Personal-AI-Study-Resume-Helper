# Personal AI Study & Resume Helper

A Streamlit application with:
- AI Study Assistant powered by Gemini
- Resume PDF generator
- Python Skill Assessment feedback
- AI Interview practice
- SQLite learning-history dashboard
- Dark premium UI

## 1. Requirements
Install Python 3.10+.

## 2. Setup
Open a terminal in this folder:

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

## 3. Add Gemini API key
Copy `.env.example` and rename the copy to `.env`.
Put your own key after `GEMINI_API_KEY=`.

Do not share your `.env` file or upload it to GitHub.

## 4. Run
```bash
python -m streamlit run main.py
```

## Notes
- The first AI request needs an internet connection and a working Gemini API key.
- Resume PDF creation works locally and does not need an API key.
- Learning history is stored in `student_data.db` in this folder.
- The skill assessment page currently evaluates the submitted text generally because it does not yet have a built-in question bank.
