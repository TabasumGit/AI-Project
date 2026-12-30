# A token is a small unit of text that an LLM processes.
# A token can be:

# A complete word.

# Part of a word.

# A number.

# A punctuation mark.

# A space combined with text.

import ollama
text= "I am learning Large Language MOdel Engineering using Pythonn and Ollama"

# Generate token Id ising ollama's tokenizer

try:
    response = ollama.chat(
        model = "llama3.2:1b",
        messages= [
            {
                "role":"user",
                "content":"In the context of LLM, What is a token? Answer in one sentence"
            }
        ],
        options={
                "num_predict": 50
            }
    )
    print("\nResponse:")
    print(response.message.content)

    print("\nToken Statistics:")
    print("Input tokens:", response.prompt_eval_count)
    print("Output tokens:", response.eval_count)
except Exception as e:
    print("Error:", e)