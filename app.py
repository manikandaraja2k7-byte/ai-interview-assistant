
import streamlit as st
from groq import Groq

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI_INTERVIEW_ASSIST",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI_INTERVIEW ASSIST")
st.caption("Manikandaraja")

# --------------------------------
# GROQ API KEY
# --------------------------------

key = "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"

client = Groq(api_key=key)

# --------------------------------
# JOB ROLE SELECTION
# --------------------------------

role = st.selectbox(
    "JOB_ROLE 😎",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Full Stack Developer"
    ]
)

# --------------------------------
# EXPERIENCE LEVEL
# --------------------------------

level = st.selectbox(
    "Level 🥷",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

# --------------------------------
# SIDEBAR - YOUR PROFILE
# --------------------------------

with st.sidebar.expander("👤 Your Profile", expanded=False):

    st.write("Name: Manikandaraja")
    st.write("Age: 19")
    st.write("College: Sethu Institute of Technology")
    st.write("Year: 3rd Year")
    st.write("Intro: Awesome!!")

    st.write("""
    Hello, my name is Manikandaraja S.

    I am currently pursuing my 3rd year B.Tech
    in Artificial Intelligence and Data Science
    at Sethu Institute of Technology.
    """)

# --------------------------------
# SIDEBAR - PROJECT DESCRIPTION
# --------------------------------

with st.sidebar.expander("📋 Project Description", expanded=False):

    st.write("Title: AI_INTERVIEW ASSISTANT")

    st.write("Explanation:")

    st.write("""
    AI Interview Assistant is an AI-powered
    application designed to help students
    prepare for job interviews.

    It generates interview questions based on
    the user's profile, skills, and project details.

    It uses AI models such as OpenAI and Qwen
    to provide intelligent answers and feedback.

    It helps users improve their technical knowledge,
    communication skills, and interview confidence.
    """)

# --------------------------------
# AI MODEL SELECTION
# --------------------------------

models = st.sidebar.radio(
    "AI_MODEL 🤖",
    [
        "OPEN_AI",
        "QWEN_AI"
    ]
)

Model = {
    "OPEN_AI": "openai/gpt-oss-120b",
    "QWEN_AI": "qwen/qwen3-32b"
}

# --------------------------------
# INTERVIEW PROMPT
# --------------------------------

prompt = f"""
You are an experienced technical interviewer
with 10 years of experience.

Generate exactly 5 interview questions for:

Job Role: {role}
Experience Level: {level}

Requirements:

1. Questions must match the selected job role.
2. Questions must match the selected experience level.
3. Include technical and practical questions.
4. Number the questions from 1 to 5.
5. Make the questions clear and professional.
6. Do not provide answers unless requested.
"""

# --------------------------------
# GENERATE RESPONSE BUTTON
# --------------------------------

if st.button("Generate Response 🚀"):

    with st.spinner("Loading... 🏃"):

        try:

            response = client.chat.completions.create(

                model=Model[models],

                messages=[
                    {
                        "role": "system",
                        "content": """
                        You are a professional technical interviewer.
                        Ask relevant and practical interview questions.
                        """
                    },

                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.7
            )

            # Get AI response
            output = response.choices[0].message.content

            # Display result
            st.success(
                "Interview Questions Generated Successfully! 🎉"
            )

            st.subheader("🎯 Your Interview Questions")

            st.write(output)

        except Exception as e:

            st.error(f"Something went wrong: {e}")
