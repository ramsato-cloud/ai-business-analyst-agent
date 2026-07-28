from orchestrator import process_requirement


requirement = """
Build a mobile banking application.

Customers should be able to:

- Login securely
- View account balance
- Transfer money
- Receive notifications

"""


result = process_requirement(requirement)


print("\n===== BUSINESS ANALYSIS =====")
print(result["business_analysis"])


print("\n===== USER STORIES =====")
print(result["user_stories"])


print("\n===== TEST CASES =====")
print(result["test_cases"])