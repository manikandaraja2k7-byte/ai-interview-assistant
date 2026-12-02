import streamlit as st
from groq import Groq

st.set_page_config (page_title ="ai_interview_assistant")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by RAJA")
role = st.selectbox("Job role" ,["python developer","java developer","data Analyst","full srtack developer"])
key = st.secrets("GROQ_API_KEY")
client =Groq(api_key =key)

prompt = "generate 5 interview questions for the role of  " + role
                 
if st.button("generate response") :
  response = client.chat.completions.create(
    model = "openai-gpt-oss-120b",
    messages = [{"role":"system","content":"you are a 10 years experienced technical interviewer"},{"role":"user","content": prompt}],temperature = 0.7)
   output = response.choices[0].message.content
st.write(output)


  
  

