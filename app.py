import streamlit as st
from groq import Groq

st.set_page_config (page_title ="ai_interview_assistant")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by RAJA")
role = st.selectbox("Job role" ,["python developer","java developer","data Analyst","full srtack developer"])
