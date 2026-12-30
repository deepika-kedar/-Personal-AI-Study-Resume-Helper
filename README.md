# 🎓 Personal AI Study & Resume Helper

An AI-powered learning and career assistance application built using Python, Streamlit, and Google Gemini.

The application helps students learn programming concepts, improve their resumes, practice technical interviews, and track their learning progress through an interactive dashboard.

## 🚀 Project Overview

Personal AI Study & Resume Helper is designed to provide students with an integrated platform for learning and career preparation.

It combines Generative AI capabilities with practical student-focused tools in one application.

## ✨ Key Features

### 1. 📚 AI Study Assistant
- Get AI-generated explanations for programming concepts.
- Understand technical topics with AI assistance.
- Get learning support using Google Gemini.

### 2. 📄 Resume Helper
- Generate resume content with AI assistance.
- Create and download resumes in PDF format.
- Simplify resume preparation for students and freshers.

### 3. 💻 Python Skill Assessment
- Submit Python-related answers.
- Receive AI-generated evaluation and feedback.
- Identify areas for improvement.

### 4. 🎤 AI Interview Practice
- Generate interview questions using AI.
- Submit answers for evaluation.
- Receive scores, feedback, and sample answers.

### 5. 📊 Student Dashboard
- Track saved learning sessions.
- View learning history.
- Store learning records using SQLite.

### 6. 🌙 Dark Premium UI
- Clean and interactive Streamlit interface.
- Simple navigation between application modules.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini API | Generative AI integration |
| SQLite | Learning history database |
| ReportLab | PDF generation |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
Personal_AI_Study_Resume_Helper/
│
├── main.py
├── ai_engine.py
├── dashboard.py
├── interview.py
├── skill_assessment.py
├── resume_builder.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10 or above
- Git
- Google Gemini API Key

### Step 1: Clone the Repository

```bash
git clone https://github.com/deepika-kedar/-Personal-AI-Study-Resume-Helper.git
```

### Step 2: Open the Project Folder

```bash
cd -Personal-AI-Study-Resume-Helper
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure Gemini API Key

1. Create a copy of `.env.example`.
2. Rename the copied file to `.env`.
3. Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.8-flash
```

**Important:** Never upload your `.env` file or share your API key publicly.

### Step 6: Run the Application

```bash
python -m streamlit run main.py
```

The application will open in your web browser.

## 🗄️ Database

The application uses SQLite to store student learning history locally.

The database file `student_data.db` is created in the project folder when the application uses the learning-history functionality.

## 🔮 Future Improvements

- Expand the Python assessment question bank.
- Add more programming languages.
- Improve personalized learning recommendations.
- Add more AI-powered career preparation features.
- Enhance dashboard analytics and progress tracking.

## 👩‍💻 Developer

**Deepika Kedar**

Aspiring AI Developer | Python | Generative AI | Streamlit

## 📌 Project Status

Developed as a practical AI Developer project to explore Generative AI integration, Python application development, and student-focused AI solutions.

---

⭐ If you find this project interesting, feel free to explore the repository!