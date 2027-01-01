# Day 12 - n8n Workflow: AI News to Study Notes

Built my first n8n workflow on n8n Cloud. No code, only connected boxes.

Workflow: Manual Trigger -> HTTP Request -> Edit Fields -> Basic LLM Chain

- Manual Trigger starts the workflow.
- HTTP Request calls the Hacker News API for the latest AI news.
- Edit Fields keeps only the headlines and joins them into one field called articles.
- Basic LLM Chain sends the headlines to the Groq model with a prompt to turn them into simple study notes.

The workflow file is `Day 12 - AI News to Study Notes.json` in this repo. Import it in n8n to run it.
