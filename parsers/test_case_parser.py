import re


def extract_test_cases(ai_response):

    test_cases = []

    blocks = re.findall(
        r"TEST_CASE_START(.*?)TEST_CASE_END",
        ai_response,
        re.DOTALL
    )

    for block in blocks:

        tc_id = re.search(r"Test Case ID:\s*(.*)", block)
        related_story = re.search(r"Related Story:\s*(.*)", block)
        scenario = re.search(r"Test Scenario:\s*(.*)", block)
        precondition = re.search(r"Precondition:\s*(.*)", block)

        steps = re.search(
            r"Test Steps:\s*(.*?)Expected Result:",
            block,
            re.DOTALL
        )

        expected = re.search(
            r"Expected Result:\s*(.*?)Priority:",
            block,
            re.DOTALL
        )

        priority = re.search(r"Priority:\s*(.*)", block)

        test_cases.append({
            "Test Case ID": tc_id.group(1).strip() if tc_id else "",
            "Related Story": related_story.group(1).strip() if related_story else "",
            "Scenario": scenario.group(1).strip() if scenario else "",
            "Precondition": precondition.group(1).strip() if precondition else "",
            "Steps": steps.group(1).strip() if steps else "",
            "Expected Result": expected.group(1).strip() if expected else "",
            "Priority": priority.group(1).strip() if priority else ""
        })

    return test_cases