# Day 6 - A Chatbot That Remembers

## What I learned
- LLM has no memory. Every call is fresh.
- We save old messages in a history list and send full list every time.
- SystemMessage gives persona, HumanMessage is user, AIMessage is reply.
- History grows, so tokens, time and cost also grow.
- Trimming keeps only last few messages, but system message always stays.

## What I built
- Studybuddy/chat.py
 - StudyBuddy persona: friendly tutor, simple words, one example, one check question at end
 - chat(history, user_text) returns reply and updated history
 - trim_history() keeps system message + last 4 messages

## Test
- Topic: AIML exam, Machine Learning difficult
- Before trimming (MAX_MESSAGES = 20): history grew 3, 5, 7 and it remembered my AIML exam and difficult topic.
- After trimming (MAX_MESSAGES = 4): history stayed at 5. After supervised, unsupervised and reinforcement learning questions, it forgot ,my exam and difficult topic and said it does not have that info saved.

## Key takeaway
Memory is not magic. It is just a list we send again. Trimming saves tokens but old information is lost, so we must choose how much to keep.
