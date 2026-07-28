from agents.business_analyst_agent import business_analyst_agent
from agents.qa_agent import qa_agent

from user_story_parser import extract_user_stories
from test_case_parser import extract_test_cases


def process_requirement(requirement):

    print("🚀 Starting AI Agent Workflow")


    # Step 1: Business Analyst Agent
    print("📌 Running Business Analyst Agent...")

    ba_output = business_analyst_agent(requirement)


    # Step 2: Extract User Stories
    print("📌 Extracting User Stories...")

    user_stories = extract_user_stories(
        ba_output
    )


    # Step 3: QA Agent
    print("📌 Running QA Agent...")

    qa_output = qa_agent(
        user_stories
    )


    # Step 4: Extract Test Cases
    print("📌 Extracting Test Cases...")

    test_cases = extract_test_cases(
        qa_output
    )


    return {

        "business_analysis": ba_output,

        "user_stories": user_stories,

        "test_cases": test_cases

    }