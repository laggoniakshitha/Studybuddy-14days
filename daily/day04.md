# Day 4 - Prompt Templates and LCEL Chains

## What I built
- explain_chain: explain_prompt | llm | parser
- study_chain: explanation -> revision_prompt -> llm -> parser
- Input: {topic, level} - school / college / professional

## Diagram
Input {topic, level} -> explain_prompt -> LLM -> StrOutputParser -> revision_prompt -> LLM + Parser -> 3 revision points

## Batch test
Used .batch() on 3 topics:
- Photosynthesis (school)
- Newton's Laws (college)
- Inflation (professional)

## Learning
LCEL pipe | connects steps. Output of one step becomes input of next step. ChatPromptTemplate makes prompt reusable for any topic and level.
