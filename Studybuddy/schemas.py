from typing import List
from pydantic import BaseModel, Field, field_validator

class Flashcard(BaseModel):
    front: str = Field(description="Question or term on front of card")
    back: str = Field(description="Short answer on back of card")

class FlashcardSet(BaseModel):
    topic: str = Field(description="Topic of flashcards")
    cards: List[Flashcard] = Field(description="Exactly 5 flashcards")

    @field_validator("cards")
    @classmethod
    def check_five_cards(cls, v):
        if len(v) != 5:
            raise ValueError("Must have exactly 5 flashcards")
        return v

class QuizQuestion(BaseModel):
    question: str = Field(description="Quiz question")
    options: List[str] = Field(description="Exactly 4 options")
    correct_index: int = Field(description="Index of correct option, 0 to 3")

    @field_validator("options")
    @classmethod
    def check_four_options(cls, v):
        if len(v) != 4:
            raise ValueError("Must have exactly 4 options")
        return v

    @field_validator("correct_index")
    @classmethod
    def check_correct_index(cls, v):
        if not 0 <= v <= 3:
            raise ValueError("correct_index must be between 0 and 3")
        return v

class QuizSet(BaseModel):
    topic: str = Field(description="Topic of quiz")
    questions: List[QuizQuestion] = Field(description="Exactly 3 quiz questions")

    @field_validator("questions")
    @classmethod
    def check_three_questions(cls, v):
        if len(v) != 3:
            raise ValueError("Must have exactly 3 questions")
        return v
