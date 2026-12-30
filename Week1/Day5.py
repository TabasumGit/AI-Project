import ollama

messages =[
    {
    "role" :"system",
    "content":"You are strict python teacher. explain in very simple way"
    },
    {
        "role":"user",
        "content":"what is for loop in python"
    }
]

response = ollama.chat(
    model="llama3.2:1b",
    messages=messages
)
print("First answer:")
print(response.message.content)
# Save the assistant's response
messages.append(response.message)

# Ask a second question

messages.append({
    "role":"user",
    "content":"Give me another example."
 })

response =ollama.chat(
    model="llama3.2:1b",
    messages=messages
)
print("\n Second answer")
print(response.message.content)
