import ollama


def qa_agent(user_stories):

    prompt = f"""
You are a QA Test Case Generator.

Your ONLY job is to generate structured test cases.

Input User Stories:

{user_stories}


STRICT OUTPUT RULES:

- Do NOT add introduction.
- Do NOT add summary.
- Do NOT add explanations.
- Do NOT use markdown (**).
- Do NOT write Positive Test Case or Negative Test Case headings.
- Generate ONLY between TEST_CASE_START and TEST_CASE_END.


Use exactly this format:


TEST_CASE_START

Test Case ID: TC001

Related Story: US001

Test Scenario:
Verify login functionality.

Precondition:
User has registered account.

Test Steps:
1. Step one
2. Step two
3. Step three

Expected Result:
Expected system behaviour.

Priority:
High

TEST_CASE_END


Generate multiple test cases.

Include:
- Positive scenarios
- Negative scenarios
- Validation scenarios


Remember:
The output will be consumed by a Python parser.
Formatting accuracy is more important than explanation.
"""


    response = ollama.chat(

        model="llama3.2",

        messages=[

            {
                "role": "system",
                "content": "You are an expert QA Test Engineer."
            },

            {
                "role": "user",
                "content": prompt
            }

        ]

    )


    return response["message"]["content"]