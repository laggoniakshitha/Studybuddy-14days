import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage

from Studybuddy.chains import study_chain, make_flashcards, summarise_map_reduce
from Studybuddy.chat import chat, new_history
from Studybuddy.loaders import load_pdf

st.set_page_config(page_title="StudyBuddy", page_icon="📚")
st.title("📚 StudyBuddy")
st.caption("Your AI-powered learning assistant")

if "history" not in st.session_state:
    st.session_state.history = new_history()
if "explanation" not in st.session_state:
    st.session_state.explanation = ""
if "flashcards" not in st.session_state:
    st.session_state.flashcards = None
    if "summary" not in st.session_state:
        st.session_state.summary = ""

with st.sidebar:
    st.header("Study Tools")
    topic = st.text_input("Topic", placeholder="e.g. Photosynthesis")
    level = st.selectbox("Level", ["beginner", "intermediate", "advanced"])

    if st.button("Explain"):
        if topic.strip():
            with st.spinner("Explaining..."):
                st.session_state.explanation = study_chain.invoke(
                    {"topic": topic, "level": level}
                )
        else:
            st.warning("Enter a topic first")

    if st.button("Flashcards"):
        if topic.strip():
            with st.spinner("Making flashcards..."):
                st.session_state.flashcards = make_flashcards(topic)
        else:
            st.warning("Enter a topic first")

    if st.button("Summarise my notes"):
        with st.spinner("Reading your PDF..."):
            docs = load_pdf()
            st.session_state.summary = summarise_map_reduce(docs)

st.title("StudyBuddy")

if st.session_state.explanation:
    st.subheader("Explanation")
    st.write(st.session_state.explanation)

if st.session_state.flashcards:
    st.subheader("Flashcards")
    for i, card in enumerate(st.session_state.flashcards.cards, start=1):
        with st.expander(f"Card {i}: {card.front}"):
            st.write(card.back)
if st.session_state.summary:
    st.subheader("Notes Summary")
    st.write(st.session_state.summary)

st.subheader("Chat with StudyBuddy")

for msg in st.session_state.history:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

user_text = st.chat_input("Ask a doubt...")

if user_text:
    with st.chat_message("user"):
        st.write(user_text)
    with st.spinner("Thinking..."):
        reply, history = chat(st.session_state.history, user_text)
    st.session_state.history = history
    with st.chat_message("assistant"):
        st.write(reply)