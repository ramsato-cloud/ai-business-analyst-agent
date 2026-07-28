from test_case_generator import create_test_case_excel

sample = [
    {
        "Test Case ID": "TC001",
        "Related Story": "US001",
        "Scenario": "Verify Login",
        "Precondition": "User account exists",
        "Steps": "1. Open App\n2. Enter credentials\n3. Click Login",
        "Expected Result": "User logs in successfully",
        "Priority": "High"
    },
    {
        "Test Case ID": "TC002",
        "Related Story": "US002",
        "Scenario": "Verify Account Balance",
        "Precondition": "User is logged in",
        "Steps": "1. Navigate to Dashboard",
        "Expected Result": "Account balance is displayed",
        "Priority": "High"
    }
]

file = create_test_case_excel(sample)

print(file)