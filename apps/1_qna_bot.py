from dotenv import load_dotenv
load_dotenv()


from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
##que = "What is the capital of France?"

st.title("Hey! Ask me anything Buddy! 👋")
st.markdown("My qna bot with langchain and google genai")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)


query = st.chat_input("Ask me anything...")
if query:
    st.session_state.messages.append({"role":"user", "content":query})
    st.chat_message("user").markdown(query)
    res = llm.invoke(query)
    st.session_state.messages.append({"role":"ai", "content":res.content})
    st.chat_message("ai").markdown(res.content)


## while True:
##    query = input("User: ")

##    if query.lower() in ["exit", "quit", "close", "stop"]:
##        print("Goodbye! Have a great day!")
##        break
##    res = llm.invoke(query)
##    print("AI: ", res.content, "\n")


