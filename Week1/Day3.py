import ollama

response = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {
            "role":"user",
            "content" :"explain Artificial Intelligence in simple words."
        }
    ],
    options ={
        "temperature":0.5,
        "top_p":0.9,
        "num_predict":100
    })

print("Response:")
print(response.message.content)

print("\n Tken Statistics : ")
# prompt_eval_count = Total input tokens processed.
print("Input token:", response.prompt_eval_count)
# eval_count = Total output tokens generated.
print("Output token:", response.eval_count)