
"""There are 3 roles:
SYSTEM
You provide instructions

"You are a Python teacher. Explain in simple words."

USER
You ask a question

"What is a variable?"

ASSISTANT
Llama generates the answer

"A variable is a container used to store data in Python."""

import ollama

response = ollama.chat(
    model="llama3.2:1b",
    messages=[
    {
        "role": "system",
        "content": "You are a Python teacher."
    },
    {
        "role": "user",
        "content": "What is a variable?"
    },
    {
        "role": "assistant",
        "content": "A variable stores a value."
    },
    {
        "role": "user",
        "content": "Give me an example."
    }
],
    options ={
        "temperature":0.1,
         "top_p":0.9,
         "num_predict":300

    }
)
# Temperature is a setting in an LLM (Large Language Model) that controls how random or predictable the model's answers are.
""" 0.2 → highly deterministic, low creativity.

1.0 → typical creative‑balanced output.

1.5 → more imaginative, but potentially less reliable"""


print("Response:")
print(response.message.content)
print("input token",response.prompt_eval_count)
print("output token", response.eval_count)