
import streamlit as st
from question_generator import generate_questions

st.set_page_config(
    page_title="AI Question Paper Generator",
    page_icon="📝"
)

st.title("AI Question Paper Generator")

st.write("Generate MCQs and descriptive questions using AI.")

subject = st.text_input("Enter Subject Name")

topics = st.text_input("Enter Topics")

difficulty = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)

num_mcqs = st.number_input(
    "Number of MCQs",
    min_value=1,
    max_value=50,
    value=5
)

num_descriptive = st.number_input(
    "Number of Descriptive Questions",
    min_value=1,
    max_value=20,
    value=5
)

if st.button("Generate Question Paper"):

    if subject.strip() and topics.strip():

        try:
            with st.spinner("Generating Question Paper..."):

                result = generate_questions(
                    subject,
                    topics,
                    difficulty,
                    num_mcqs,
                    num_descriptive
                )

            st.success("Question Paper Generated Successfully!")

            st.subheader("Question Paper")

            st.write("**Subject:**", result["subject"])
            st.write("**Difficulty:**", result["difficulty"])

            st.subheader("Multiple Choice Questions")

            for i, mcq in enumerate(result["mcqs"], start=1):

                st.write(f"**Q{i}. {mcq['question']}**")

                for option, value in mcq["options"].items():
                    st.write(f"{option}. {value}")

                with st.expander("View Correct Answer"):
                    st.write(mcq["correct_answer"])

            st.subheader("Descriptive Questions")

            for i, question in enumerate(
                result["descriptive_questions"], start=1
            ):

                st.write(f"**Q{i}. {question['question']}**")

                with st.expander("View Answer"):
                    st.write(question["answer"])

            st.download_button(
                label="Download Question Paper JSON",
                data=__import__("json").dumps(
                    result, indent=4
                ),
                file_name="question_paper.json",
                mime="application/json"
            )

        except Exception as e:
            st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter subject and topics.")
