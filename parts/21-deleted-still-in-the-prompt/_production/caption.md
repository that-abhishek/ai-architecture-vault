ENGINEERING · Your AI chatbot deleted the customer's phone number. The next 3 prompts still had it.

She asked the support bot to forget her number. Its memory deleted it right away. But every reply also sends the last 10 turns of chat history, word for word, and her number was still in there. It only left the prompt when it aged out of the context window. With a running summary, it never left.

3 rules for a delete that works in an LLM app:
1. List every place the user's words get copied before you build the delete: memory, chat history, summary.
2. On a withdrawal, redact the original message, not just the stored fact.
3. Test the delete by searching the next prompt, not the database.

I ran this as a 40-turn simulation (no model called). The code is in the open vault, link in bio.

Save this for your next AI agent design review.

#aiengineering #llm #aiagents #contextengineering #dataprivacy
