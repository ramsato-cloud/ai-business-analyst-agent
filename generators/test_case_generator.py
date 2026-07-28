from openpyxl import Workbook
import os


def create_test_case_excel(test_cases):

    os.makedirs("output", exist_ok=True)

    workbook = Workbook()

    sheet = workbook.active
    sheet.title = "Test Cases"

    headers = [
        "Test Case ID",
        "Related Story",
        "Scenario",
        "Precondition",
        "Test Steps",
        "Expected Result",
        "Priority"
    ]

    sheet.append(headers)

    for test_case in test_cases:

        sheet.append([
            test_case["Test Case ID"],
            test_case["Related Story"],
            test_case["Scenario"],
            test_case["Precondition"],
            test_case["Steps"],
            test_case["Expected Result"],
            test_case["Priority"]
        ])

    file_path = "output/Test_Cases.xlsx"

    workbook.save(file_path)

    return file_path