import streamlit as st
import google.generativeai as genai
from PIL import Image


# ---------------------------------------
# Load Environment Variables
# ---------------------------------------


GOOGLE_API_KEY = "AQ.Ab8RN6KFDODhTjWk094D7wTBUOMAWfP80p7fCsmNzqI0PKbZPw"

genai.configure(api_key=GOOGLE_API_KEY)

model = genai.GenerativeModel("gemini-3.6-flash")


# ---------------------------------------
# Page Configuration
# ---------------------------------------
st.set_page_config(
    page_title="🎓 AI Study Buddy",
    page_icon="📚",
    layout="wide"
)


# ---------------------------------------
# Initialize Session State
# ---------------------------------------
if "classification_result" not in st.session_state:
    st.session_state.classification_result = None

if "food_image" not in st.session_state:
    st.session_state.food_image = None

if "question_answer" not in st.session_state:
    st.session_state.question_answer = None


# ---------------------------------------
# Title
# ---------------------------------------
st.title("🎓 AI Study Buddy")

st.write(
    "Upload a textbook page, notes, or educational diagram "
    "and get simple explanations, summaries, questions, and MCQs using Gemini AI."
    "using Gemini 3.6 Flash."
)


# ---------------------------------------
# Image Upload
# ---------------------------------------
uploaded_file = st.file_uploader(
    "Upload a Food Image",
    type=["jpg", "jpeg", "png"]
)


# ---------------------------------------
# Process Uploaded Image
# ---------------------------------------
if uploaded_file is not None:

    image = Image.open(uploaded_file)

    # Store image in session state
    st.session_state.food_image = image.copy()

    # Display image and button
    col1, col2 = st.columns([1.5, 1])

    with col1:

        display_image = image.copy()
        display_image.thumbnail((600, 500))

        st.image(
            display_image,
            caption="Uploaded Food Image",
            use_container_width=True
        )

    with col2:

        st.subheader("🔍 Classification")

        classify_button = st.button(
            "Classify Food",
            use_container_width=True
        )

        if classify_button:

            with st.spinner("Analyzing image..."):

                prompt = """
                You are an AI Study Buddy and Multimodal Learning Assistant.

                Analyze the uploaded educational image carefully. The image may contain:
                - A textbook page
                - Study notes
                - Handwritten notes
                - A science diagram
                - A mathematical problem
                - A chart or graph
                - A map
                - An educational illustration

                Your goal is to help a student understand the uploaded study material clearly.

                Perform the following tasks:

                1. TOPIC IDENTIFICATION
                Identify the main subject and topic visible in the image.

                2. CONTENT EXTRACTION
                Extract the important information that is clearly visible in the image.

                Include important:
                - Facts
                - Definitions
                - Formulas
                - Names
                - Dates
                - Labels
                - Examples
                - Key concepts

                Do not invent information that is not visible in the image.

                3. SIMPLE EXPLANATION
                Explain the main concept in simple, beginner-friendly language.

                4. IMPORTANT TERMS
                Identify important terms from the content and explain each term in simple language.

                5. KEY POINTS
                Provide the most important points that the student should remember.

                6. SUMMARY
                Create a short and easy-to-revise summary of the uploaded material.

                7. DIAGRAM / IMAGE ANALYSIS
                If the image contains a diagram, chart, graph, map, or labeled illustration:
                - Identify the visible labels.
                - Explain the important parts.
                - Explain what the diagram represents.
                - Describe the process or relationship shown.

                If a label or section is unclear, write "[unclear]" instead of guessing.

                8. EXAM REVISION POINTS
                Provide 3 to 5 important points that a student should remember for an examination.

                OUTPUT FORMAT:

                ## 📚 Topic
                [Main topic]

                ## 📝 Important Information
                - Important point 1
                - Important point 2
                - Important point 3

                ## 💡 Simple Explanation
                [Explain the concept in simple language]

                ## 📖 Important Terms

                | Term | Simple Definition |
                |---|---|
                | Term 1 | Definition |
                | Term 2 | Definition |

                ## 🔑 Key Points
                - Key point 1
                - Key point 2
                - Key point 3

                ## 📌 Short Summary
                [Short revision-friendly summary]

                ## 🎯 Exam Revision Points
                1. Important point
                2. Important point
                3. Important point

                IMPORTANT RULES:
                - Do NOT generate questions.
                - Do NOT generate MCQs.
                - Do NOT generate quizzes.
                - Do NOT generate flashcards.
                - Only provide explanation, important information, key points, summary, and exam revision points.
                - Base the response primarily on the uploaded image.
                - Do not invent facts, labels, formulas, names, or numbers.
                - If something is unclear, explicitly write "[unclear]".
                - Keep the explanation student-friendly and concise.
                """

                response = model.generate_content(
                    [prompt, st.session_state.food_image]
                )

                # Save result in session state
                st.session_state.classification_result = response.text

                # Clear previous question answer
                st.session_state.question_answer = None


# ---------------------------------------
# Display Classification Result
# ---------------------------------------
if st.session_state.classification_result:

    st.divider()

    st.subheader("📊 Analysis Result")

    st.markdown(
        st.session_state.classification_result
    )


# ---------------------------------------
# Follow-up Question Section
# ---------------------------------------
if st.session_state.food_image is not None:

    st.divider()

    st.subheader("💬 Ask About This Study Material")

    st.write(
        "Have a question about this study material? "
        "Ask Gemini and get a simple explanation."
    )

    # Form prevents execution while typing
    with st.form("question_form"):

        user_question = st.text_input(
            "Your Question",
            placeholder="Example: What is the process of photosynthesis?"
        )

        ask_button = st.form_submit_button(
            "🤖 Ask Gemini",
            use_container_width=True
        )

    # ---------------------------------------
    # Process Follow-up Question
    # ---------------------------------------
    if ask_button:

        if user_question.strip() == "":

            st.warning("Please enter a question.")

        else:

            with st.spinner("Gemini is thinking..."):

               question_prompt = f"""
                You are an AI Study Buddy helping a student understand uploaded study material.

                Look carefully at the uploaded educational image and answer the student's question.

                The uploaded image may contain:
                - Textbook content
                - Notes
                - Handwritten notes
                - Diagrams
                - Charts
                - Graphs
                - Maps
                - Mathematical problems
                - Science illustrations

                Answer the student's question primarily using the information visible in the uploaded image.

                Student's Question:
                {user_question}

                Instructions:

                1. Give a clear and simple answer.
                2. Explain difficult concepts step by step.
                3. Use examples when they help understanding.
                4. If the question relates to a formula, explain the formula and its meaning.
                5. If the question relates to a diagram, explain the relevant parts.
                6. If the question asks for exam preparation, provide concise examination-oriented points.
                7. If appropriate, provide bullet points or a small table.
                8. Do not invent information that cannot be determined from the image.
                9. If the required information is not visible in the image, clearly say:
                "This information is not clearly available in the uploaded image."
                10. If part of the image is unclear, mention the uncertainty rather than guessing.

                OUTPUT FORMAT:

                ## 💡 Answer

                [Clear answer to the student's question]

                ## 📖 Explanation

                [Simple explanation]

                ## 🔑 Key Point

                [One important point to remember]

                If the student asks for questions, MCQs, examples, formulas, or revision notes, format the response appropriately.

                Keep the response educational, concise, and easy for a student to understand.
                """

            question_response = model.generate_content(
                    [
                        question_prompt,
                        st.session_state.food_image
                    ]
                )

                # Store answer
            st.session_state.question_answer = (
                    question_response.text
                )


# ---------------------------------------
# Display Gemini Answer
# ---------------------------------------
if st.session_state.question_answer:

    st.subheader("🤖 Gemini's Answer")

    st.markdown(
        st.session_state.question_answer
    )