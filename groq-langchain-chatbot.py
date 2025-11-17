'''
Simple Langchain Streamlit App with Groq
A begineer friendly version focusing on core concepts
'''
import os
import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate

## page config
st.set_page_config(page_title="Simple LangChain Chatbot with Groq", page_icon="🚀")

## Title
st.title("🚀Simple LangChain Chat with Groq")
st.markdown("Learn LangChain basics with Groq's ultra-fast interface!")

with st.sidebar:
    st.header("Settings")

    # API key
    api_key = st.text_input("GROQ API Key", type="password", help="Get free API Key at console.groq.com")

    # Model selection
    model_name = st.selectbox(
        "Model",
        ["llama-3.1-8b-instant","llama-3.1-70b","mixtral-8x7b"],
        index=0
    )

    # clear button
    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

    ## initialize LLM
@st.cache_resource
def get_chain(api_key, moel_name):
    if not api_key:
        return None
            
    # Initialize the GROQ Model
    llm=ChatGroq(groq_api_key=api_key,
                    model_name=model_name,
                    temperature=0.7,
                    streaming=True)
            
    # chat prompt template
    prompt = ChatPromptTemplate.from_messages([
        ("system","You are a helpful assistant powered by Groq.Answers questions clearly and concisely."),
        ("user","{question}")
    ])

    # create chain
    chain = prompt | llm | StrOutputParser()
    return chain

# get chain
chain = get_chain(api_key, model_name)

if not chain:
    st.warning("⚠️ Please enter your Groq API Key in sidebar to start Chatting!")
    st.markdown("[Get your API Key here](https://console.groq.com)")
else:
    # Display the chay messages
    for message in st.session_state.messages:
        with st.chat_message(message['role']):
            st.write(message['content'])

    # Chat Input
    if question:=st.chat_input("Ask me anything"):
        # add message to session state
        st.session_state.messages.append({"role":"user", "content":question})
        with st.chat_message("user"):
            st.write(question)

        # Generate response
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""

            try:
                # Stream response from Groq
                for chunk in chain.stream({"question": question}):
                    full_response += chunk
                    message_placeholder.markdown(full_response + " ")

                message_placeholder.markdown(full_response)

                # Add to history
                st.session_state.messages.append({"role":"assistant", "content": full_response})

            except Exception as e:
                st.error(f"❌ Error: {str(e)}")                   