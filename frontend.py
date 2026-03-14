import streamlit as st
st.title("PDF RAG-Project")
uploaded_file=st.file_uploader("PDF", type="pdf")
if uploaded_file is not None:
    st.success("pdf uploaded successfully")
    with open("uploaded.pdf","wb") as f:
        f.write(uploaded_file.getbuffer())
    st.write("File saved")
user=st.chat_input("msg")
bot=st.chat_input("bot.msg")