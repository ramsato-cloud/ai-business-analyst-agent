import ollama


def generate_business_analysis(requirement):

    prompt = f"""

You are a senior Business Analyst with 10+ years experience.

Analyze this business requirement:

{requirement}


Generate the following sections:


## BUSINESS SUMMARY

Provide a short business overview.


## FUNCTIONAL REQUIREMENTS

Create numbered functional requirements.


## USER STORIES

IMPORTANT:
Follow this exact format:

USER_STORY_START

Story ID: US001

User Story:
As a <user>, I want <feature>, so that <benefit>

Acceptance Criteria:
- Given ...
- When ...
- Then ...

Priority:
High

USER_STORY_END


Create multiple user stories using this format.


## RISKS AND ASSUMPTIONS

List risks and assumptions.

## TEST CASES

Generate test cases for every user story.

Use EXACTLY this format:

TEST_CASE_START

Test Case ID: TC001

Related Story: US001

Test Scenario:
Verify customer login

Precondition:
Customer has a valid account

Test Steps:
1. Open application
2. Enter username
3. Enter password
4. Click Login

Expected Result:
Customer is successfully logged in.

Priority:
High

TEST_CASE_END

Generate at least one test case for every user story.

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