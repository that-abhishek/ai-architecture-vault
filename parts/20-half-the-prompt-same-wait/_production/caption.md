ENGINEERING · How would you take an AI chatbot from 14 seconds to 1?

I halved the prompt first. It did nothing.

An LLM reads your whole prompt in one pass, like one query fetching every row. It writes the answer one token per pass, about 5 ms each, and every token waits for the one before it. So response time follows output tokens, not prompt length.

The answer on screen was 500 words. At 5 ms a token, that's about 3 seconds. It took 14.

The rest was the model thinking. Hidden reasoning tokens are still output tokens, and your user waits through every one of them. Low effort still thought. Thinking off took it from 14 seconds to 5.

What's still in those 5 seconds? Words, one pass each. So I stopped asking for sentences. The model now returns codes (REFUND, FREE_PICKUP) and my code writes the sentence. 5 seconds became 1, and the prompt never changed.

3 rules to cut LLM response time:

1. Measure output tokens before you trim the prompt. For this bot, the answer was the slow part.
2. On a lookup, switch thinking off. Turning effort down still leaves it thinking.
3. Have the model return codes and let your template write the sentence.

One small model, one question, 3 runs per case. I measured speed, not answer quality. That's the next part.

Save this for your next latency review. Send it to whoever owns your chatbot's response time.

Code and run log are in the open vault. Link in bio.

#llm #aiengineering #llmlatency #aiagents #chatbot #promptengineering #systemdesign #backendengineering #genai #llmops
