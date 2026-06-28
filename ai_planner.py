from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_plan(goal):
    prompt = f"""Create a 5-step plan for this goal:
    Goal: {goal.title}
    Deadline: {goal.deadline}

    Format strictly as:
    Step 1: action
    Step 2: action
    Step 3: action
    Step 4: action
    Step 5: action

    IMPORTANT: Do not use any bold,italic or markdown formatting."""

    response = client.chat.completions.create(model="llama-3.1-8b-instant",messages=[{"role": "user", "content": prompt}])

    raw_text = response.choices[0].message.content
    steps = []
    for line in raw_text.splitlines():
        line = line.strip()
        if line.startswith("Step"):
            step_text = line.split(":", 1)[1].strip()
            steps.append(step_text)
    return steps