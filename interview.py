from ai_engine import ask_ai

def generate_interview_question(role):
    prompt = f"""
You are a professional technical interviewer.
Generate ONE clear interview question suitable for a fresher applying for: {role}.
Do not provide the answer yet. Keep it relevant to the role.
"""
    return ask_ai(prompt)

def evaluate_interview_answer(question, answer):
    prompt = f"""
You are a supportive technical interview coach for freshers.
Evaluate the candidate's answer.

Question: {question}
Candidate answer: {answer}

Give:
1. Score out of 10
2. What was good
3. What needs improvement
4. A stronger sample answer in simple English
5. One practical interview tip
Be constructive and do not invent experience or qualifications.
"""
    return ask_ai(prompt)
