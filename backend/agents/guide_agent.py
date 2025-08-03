import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file (e.g., OpenAI API key)
load_dotenv()

# Initialize OpenAI client with API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def guide_agent(user_question, context_text):
    """
    This agent helps students learn by guiding them toward the answer
    using the book context, without giving the answer directly.

    Args:
        user_question (str): The student's question.
        context_text (str): Relevant book text to guide the student.

    Returns:
        str: GPT-generated guidance message (hints or questions).
    """

    # Construct prompt instructing GPT to act as a friendly guide
    prompt = f"""
You are Guruji, a helpful AI tutor guiding children through their textbooks. 
The child has asked a question: "{user_question}"

Your task is to **guide** the child toward finding the answer **within the given book context** below. 
Do NOT directly reveal the answer. Instead, use hints, ask guiding questions, and suggest where in the context they should look.

Context from book:
\"\"\"
{context_text}
\"\"\"

Now respond to the child's question in a friendly, supportive tone.
"""

    try:
        # Use GPT to generate a helpful guiding response
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # Can swap with "gpt-4" if needed
            messages=[
                {"role": "system",
                 "content": "You are a wise, friendly guide who helps children find answers by themselves."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )

        # Return GPT's message content
        return response.choices[0].message.content

    except Exception as e:
        # Fallback response on error
        return f"Oops! Something went wrong while generating a response: {str(e)}"
