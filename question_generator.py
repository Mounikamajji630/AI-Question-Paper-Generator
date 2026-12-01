
import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


def generate_questions(subject, topics, difficulty, num_mcqs, num_descriptive):

    prompt = f"""
    Generate a question paper using the following details.

    Subject: {subject}
    Topics: {topics}
    Difficulty: {difficulty}

    Generate exactly {num_mcqs} multiple-choice questions.
    Each MCQ must have exactly 4 options and one correct answer.

    Generate exactly {num_descriptive} descriptive questions.
    Provide a correct answer for each descriptive question.

    Return the result ONLY as valid JSON in this structure:

    {{
        "subject": "{subject}",
        "difficulty": "{difficulty}",
        "mcqs": [
            {{
                "question": "Question text",
                "options": {{
                    "A": "Option A",
                    "B": "Option B",
                    "C": "Option C",
                    "D": "Option D"
                }},
                "correct_answer": "A"
            }}
        ],
        "descriptive_questions": [
            {{
                "question": "Question text",
                "answer": "Correct answer"
            }}
        ]
    }}

    Do not include Markdown or explanations outside the JSON.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5
    )

    result = response.choices[0].message.content

    return json.loads(result)
