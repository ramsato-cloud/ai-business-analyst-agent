from agents.business_analyst_agent import business_analyst_agent


requirement = """
Build a mobile banking application.

Customers should be able to:
- Login securely
- View account balance
- Transfer money
- Receive notifications
"""


result = business_analyst_agent(requirement)


print(result)