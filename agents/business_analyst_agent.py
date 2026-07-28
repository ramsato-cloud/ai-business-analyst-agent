import ollama


def business_analyst_agent(requirement):

    prompt = f"""
You are a Senior Business Analyst with 10+ years experience
working in Banking and Financial Services.

Analyze the following business requirement:

{requirement}


Generate a professional Business Analysis Document containing:

1. Business Requirement Summary

2. Functional Requirements

3. Non Functional Requirements

4. User Stories

5. Acceptance Criteria

6. Risks and Assumptions


For User Stories use this format:

USER_STORY_START

Story ID:
US001

User Story:
As a customer, I want to ...

Acceptance Criteria:
Given ...
When ...
Then ...

Priority:
High

USER_STORY_END


Be detailed and professional.
"""


    response = ollama.chat(

        model="llama3.2",

        messages=[

            {
                "role": "system",
                "content": "You are an expert Business Analyst."
            },

            {
                "role": "user",
                "content": prompt
            }

        ]

    )


    return response["message"]["content"]