import streamlit as st

Que = {
    "what is the location of your company": "Our company is located in Pune, Maharashtra, India.",
    "what is your team size": "We have a talented team of 25 professionals working together.",
    "which services does your company provide": "We provide AI solutions, web development, and data analytics services."
}

st.title(" Company Chatbot")

user_input = st.text_input("Ask me a question:")

if user_input:
    response = Que.get(user_input.lower(), "I'm sorry, I don’t have information about that.")
    st.write("🤖:", response)
