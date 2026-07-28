from user_story_parser import extract_user_stories


sample = """

USER_STORY_START

Story ID: US001

User Story:
As a customer, I want to login securely.

Acceptance Criteria:
Given valid credentials.
When I login.
Then I can access dashboard.

Priority:
High

USER_STORY_END

"""


result = extract_user_stories(sample)


print(result)