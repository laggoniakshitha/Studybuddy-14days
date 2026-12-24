# Day 3 - Model Comparison
| Model | BFSI | 27*14 | Haiku | Time |
|---|---|---|---|---|
| Large Groq gpt-oss-120b | Good | 378 | Good | |
| Small Groq gpt-oss-20b | Good | 378 | Good | 0.35s |
| Ollama llama3.2:1b | Okay | 378 | Okay | 3.42s |

When to use: Large = hard tasks, Small = fast and cheap, Local Ollama = private and offline.
LLM_PROVIDER in .env switches groq/ollama without code change.
