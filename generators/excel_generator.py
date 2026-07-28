from openpyxl import Workbook
import os


def create_user_story_excel(user_stories):

    os.makedirs("output", exist_ok=True)

    workbook = Workbook()

    sheet = workbook.active
    sheet.title = "User Stories"


    headers = [
        "Story ID",
        "User Story",
        "Acceptance Criteria",
        "Priority"
    ]


    sheet.append(headers)


    for story in user_stories:

        sheet.append(
            [
                story["Story ID"],
                story["User Story"],
                story["Acceptance Criteria"],
                story["Priority"]
            ]
        )


    file_path = "output/User_Stories.xlsx"

    workbook.save(file_path)

    return file_path