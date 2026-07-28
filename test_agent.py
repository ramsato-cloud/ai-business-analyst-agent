from agent import generate_business_analysis


requirement = """
Create an online banking system where customers can:
- View account balance
- Transfer money
- Download statements
"""


result = generate_business_analysis(requirement)


print(result)