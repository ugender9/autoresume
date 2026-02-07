import openai
import os

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY", "YOUR_API_KEY"))

def ask_question(role, history, type="technical"):
    if client.api_key == "YOUR_API_KEY":
        # Mock responses for testing
        if type == "technical":
            return f"What is your experience with {role} development?"
        elif type == "behavioral":
            return f"Describe a time when you faced a challenge in your {role} role."
        elif type == "situational":
            return f"How would you handle a situation where a {role} project is behind schedule?"
        elif type == "problem_solving":
            return f"Solve this problem: Write a function to reverse a string in {role} context."
        elif type == "leadership":
            return f"How do you motivate your team as a {role}?"
        else:
            return f"What is your experience with {role} development?"

    type_prompts = {
        "technical": f"Ask a technical interview question for {role}.",
        "behavioral": f"Ask a behavioral interview question for {role}.",
        "situational": f"Ask a situational interview question for {role}.",
        "problem_solving": f"Ask a problem-solving interview question for {role}.",
        "leadership": f"Ask a leadership interview question for {role}."
    }

    prompt = f"""
You are an interviewer for {role}.
{type_prompts.get(type, "Ask a technical interview question.")}
Conversation history: {history}
Make it specific to the role and challenging.
"""
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"OpenAI error: {e}")
        return f"What is your experience with {role} development?"


def evaluate_answer(question, answer):
    if client.api_key == "YOUR_API_KEY":
        # Mock response for testing
        return '{"clarity": 8, "technical_accuracy": 7, "completeness": 6}'

    prompt = f"""
Evaluate the answer.

Question: {question}
Answer: {answer}

Score out of 10:
- clarity
- technical_accuracy
- completeness

Return ONLY JSON.
"""
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
