from agents.qa_agent import qa_agent

user_stories = """
USER_STORY_START

Story ID: US001

User Story:
As a customer, I want to login securely so that I can access my account.

Acceptance Criteria:
Given valid credentials
When I login
Then I should access my dashboard

Priority:
High

USER_STORY_END
"""

result = qa_agent(user_stories)

print(result)