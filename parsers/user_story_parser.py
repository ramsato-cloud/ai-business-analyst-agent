import re


def extract_user_stories(ai_response):

    stories = []

    blocks = re.findall(
        r"USER_STORY_START(.*?)USER_STORY_END",
        ai_response,
        re.DOTALL
    )


    for block in blocks:

        story_id = re.search(
            r"Story ID:\s*(.*)",
            block
        )

        user_story = re.search(
            r"User Story:\s*(.*)",
            block
        )

        acceptance = re.search(
            r"Acceptance Criteria:\s*(.*?)Priority:",
            block,
            re.DOTALL
        )

        priority = re.search(
            r"Priority:\s*(.*)",
            block
        )


        stories.append(
            {
                "Story ID": story_id.group(1).strip()
                if story_id else "",

                "User Story": user_story.group(1).strip()
                if user_story else "",

                "Acceptance Criteria": acceptance.group(1).strip()
                if acceptance else "",

                "Priority": priority.group(1).strip()
                if priority else ""
            }
        )


    return stories