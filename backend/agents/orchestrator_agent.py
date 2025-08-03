import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def orchestrator_agent(message: str) -> str:
    """
    Classifies the user's intent using few-shot examples:
    - 'guide' → asking for help or explanation
    - 'validate' → asking to check if their answer is correct

    Returns: "guide" or "validate"
    """
    prompt = f"""
You are an intelligent tutor assistant that decides what the student is trying to do.

You can classify each message into one of two categories:
- "guide": If the student is asking for help solving or understanding a question.
- "validate": If the student is asking whether their answer is correct or not.

Here are a few examples:

### EXAMPLES

Student: Can you help me with question 3?  
Type: guide

Student: I don’t understand this question.  
Type: guide

Student: Where is the answer to this question in the book?  
Type: guide

Student: I think the answer is photosynthesis. Am I right?  
Type: validate

Student: Is my answer okay: “India got independence in 1947”?  
Type: validate

Student: I wrote this as my answer — “Newton’s first law states that an object in motion…” — is that correct?  
Type: validate

Now classify this:

Student: "{message}"  
Type:
"""

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    classification = response.choices[0].message.content.strip().lower()
    return "guide" if "guide" in classification else "validate"
