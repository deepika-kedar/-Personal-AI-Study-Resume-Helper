from ai_engine import ask_ai

def assess_python_skill(answer):
    prompt = f"""
You are a careful Python programming examiner for beginners.
Evaluate the student's submitted answer/code. If no question was provided,
state that the evaluation is general and do not assume what the original question was.

Give:
1. Correctness (if determinable)
2. Score out of 10 with a brief reason
3. Mistakes or missing details
4. Correct explanation
5. Suggestions for improvement

Student submission:
{answer}
"""
    return ask_ai(prompt)
