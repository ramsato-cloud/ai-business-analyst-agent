import streamlit as st

from orchestrator import process_requirement

from document_generator import create_word_report
from excel_generator import create_user_story_excel
from test_case_generator import create_test_case_excel


# Session State

if "result" not in st.session_state:
    st.session_state.result = None

if "brd_file" not in st.session_state:
    st.session_state.brd_file = None

if "user_story_file" not in st.session_state:
    st.session_state.user_story_file = None

if "test_case_file" not in st.session_state:
    st.session_state.test_case_file = None



st.title("🤖 AI Business Analyst + QA Assistant")


st.write(
    """
Generate:
- Business Analysis Document
- User Stories Excel
- QA Test Cases Excel

Powered by AI Agents
"""
)


requirement = st.text_area(
    "Enter Business Requirement"
)



if st.button("🚀 Generate AI Analysis"):

    if requirement:

        with st.spinner(
            "Running BA Agent and QA Agent..."
        ):

            # Run complete workflow
            result = process_requirement(
                requirement
            )


            st.session_state.result = result


            # Generate BRD Word file

            st.session_state.brd_file = create_word_report(
                result["business_analysis"]
            )


            # Generate User Story Excel

            st.session_state.user_story_file = create_user_story_excel(
                result["user_stories"]
            )


            # Generate Test Case Excel

            st.session_state.test_case_file = create_test_case_excel(
                result["test_cases"]
            )


            st.success(
                "✅ AI Agents completed successfully"
            )


    else:

        st.warning(
            "Please enter a business requirement"
        )



# Display Results

if st.session_state.result:


    st.subheader(
        "📄 Business Analysis Report"
    )


    st.write(
        st.session_state.result["business_analysis"]
    )



    st.subheader(
        "👤 User Stories"
    )


    st.write(
        st.session_state.result["user_stories"]
    )



    st.subheader(
        "🧪 Test Cases"
    )


    st.write(
        st.session_state.result["test_cases"]
    )



    st.divider()


    col1, col2, col3 = st.columns(3)



    with col1:

        with open(
            st.session_state.brd_file,
            "rb"
        ) as f:

            st.download_button(
                "📄 Download BRD",
                f,
                file_name="Business_Analysis_Report.docx"
            )



    with col2:

        with open(
            st.session_state.user_story_file,
            "rb"
        ) as f:

            st.download_button(
                "👤 Download User Stories",
                f,
                file_name="User_Stories.xlsx"
            )



    with col3:

        with open(
            st.session_state.test_case_file,
            "rb"
        ) as f:

            st.download_button(
                "🧪 Download Test Cases",
                f,
                file_name="Test_Cases.xlsx"
            )