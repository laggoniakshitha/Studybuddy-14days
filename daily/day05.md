# Day 5 - Structured Output

## What I learned
- Pydantic models give fixed structure to LLM output
- with_structured_output() forces LLM to return that structure
- Validators check correct count

## What I built
- studybuddy/schemas.py
    - Flashcard and FlashcardSet with exactly 5 cards
    - QuizQuestion with exactly 4 options
    - QuizSet with exactly 3 questions
    - correct_index validator 0 to 3
- Updated studybuddy/chains.py
    - make_flashcards(topic)
    - make_quiz(topic)

## Test
- Topic: Photosynthesis
- Got 5 flashcards
- Played 3-question quiz in terminal
- Final Score: 3/3

## Key takeaway
Free text is hard to use in code. Structured output is like a form - every field comes in fixed place, so app can use it directly.
