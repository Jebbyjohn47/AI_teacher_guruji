import os

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessage
from utils.qa_lookup import get_answer_for_question

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def validate_agent(student_answer: str, question: str, book_name: str) -> str:
    """
    Uses GPT function calling to fetch the correct answer for a question,
    then compares it with the student's answer and gives encouraging feedback.
    """

    # Step 1: Prepare the function spec for GPT
    functions = [
        {
            "name": "get_answer_for_question",
            "description": "Fetch the correct answer for a given question from the book's QA store",
            "parameters": {
                "type": "object",
                "properties": {
                    "book_name": {"type": "string", "description": "The name of the book PDF"},
                    "question": {"type": "string", "description": "The original question"}
                },
                "required": ["book_name", "question"]
            }
        }
    ]

    # Step 2: Ask GPT to decide whether to call the tool
    messages = [
        {"role": "system", "content": "You are a kind and supportive tutor who validates student answers gently."},
        {"role": "user", "content": f"""
A student has submitted the following answer:

Student's answer: "{student_answer}"

Please compare this answer with the correct answer for the following question:
"{question}"

Use the function tool to retrieve the correct answer and compare it. Then respond warmly.
"""}
    ]

    try:
        # First call: GPT decides whether to use a tool
        response = client.chat.completions.create(
            model="gpt-4",
            messages=messages,
            functions=functions,
            function_call="auto"
        )

        # If GPT requested the tool call
        if response.choices[0].finish_reason == "function_call":
            function_call = response.choices[0].message.function_call
            args = function_call.arguments

            # Parse arguments
            import json
            parsed_args = json.loads(args)
            correct_answer = get_answer_for_question(
                book_name=parsed_args["book_name"],
                question=parsed_args["question"]
            )

            # Step 3: Feed the tool result back into GPT for evaluation
            followup = client.chat.completions.create(
                model="gpt-4",
                messages=[
                    *messages,
                    {
                        "role": "function",
                        "name": "get_answer_for_question",
                        "content": correct_answer
                    }
                ],
                temperature=0.7,
                max_tokens=300
            )

            return followup.choices[0].message.content

        # Else fallback if GPT didn’t call the function
        return response.choices[0].message.content

    except Exception as e:
        return f"Sorry, I had trouble validating your answer: {str(e)}"
