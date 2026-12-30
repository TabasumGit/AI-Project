# # Example 1: Default
# print("Hello")
# print("World")

# # Example 2: Without newline
# print("Hello", end="")
# print("World")

# # Example 3: Immediate flush
# print("Hello", end="", flush=True)
# print("World")


import ollama

response = ollama.chat(
    model="llama3.2:1b",
    messages=[{
        "role":"system",
        "content":"you are collegaue, explain in good way"
    },
    {
        "role":"system",
        "content":"what is Artificial Intelligence?"
    }
    ],
    stream=True
)

print("AI response")
"""flush = Ture do ?
Python sometimes temporarily stores printed text in an output buffer before displaying it.
flush=True tells Python:
Display the output immediately instead of waiting for the buffer to flush automatically.

end="" joins the incoming chunks without adding unwanted line breaks.

flush=True makes each chunk visible immediately.
"""
for chunk in response:
    print(chunk.message.content, end="" , flush=True)
print("\n Response completed!")