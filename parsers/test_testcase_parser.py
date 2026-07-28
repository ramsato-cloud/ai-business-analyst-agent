from test_case_parser import extract_test_cases

sample = """
TEST_CASE_START

Test Case ID: TC001

Related Story: US001

Test Scenario:
Verify secure login

Precondition:
Customer has a valid account

Test Steps:
1. Open application
2. Enter username
3. Enter password
4. Click Login

Expected Result:
Customer logs in successfully

Priority:
High

TEST_CASE_END
"""

test_cases = extract_test_cases(sample)

print(test_cases)