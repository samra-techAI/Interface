import streamlit as st 
from agent import helpfull_assistant

st.title("Talk to Agent")
st.write("This app demonstrates a conversational agent.")

user_input = st.text_input("Ask a question: ")
if st.button("Submit"):
    with st.spinner("Thinking"):
        response = helpfull_assistant.invoke(
            {"message": [{"role": "user", "content": user_input}]},
            config= {"configurable": {"thread_id: 112233"}}
        )
    st.write(response['message'][-1].content)