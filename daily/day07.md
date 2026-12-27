# Day 7 - Mini Project: StudyBuddy Web App

## What I learned
- Streamlit turns Python code into a web app. No HTML or CSS needed.
- st.sidebar, st.text_input, st.selectbox and st.button build the controls.
- st.chat_input and st.chat_message build a chat UI.
- st.session_state remembers values between reruns, like chat history.
- Every button click reruns the whole script, so results must be saved in session_state.

## What I built
- app.py in the root folder
    - Sidebar: Topic box, Level dropdown, Explain and Flashcards buttons
    - Explain uses study_chain from Day 4
    - Flashcards uses make_flashcards from Day 5, shown as expandable cards
    - Chat uses chat() and new_history() from Day 6, history saved in session_state
- Added streamlit to requirements.txt
- Fixed imports in chains.py and chat.py to use relative imports

## Test
- Topic: Artificial Intelligence, level beginner
- Explain gave a simple 3 line explanation.
- Flashcards gave 5 cards with front and back.
- Chat answered: difference between AI and Machine Learning, with one example and a quick check question.

## Run it
pip install -r requirements.txt
streamlit run app.py

## Key takeaway
I did not write new AI logic today. I connected Days 4, 5 and 6 into one app. A mini project is mostly joining old pieces with a good interface.
