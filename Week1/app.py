
import ollama
from scraper import fetch_website_contents


system_prompt = """
You are an intelligent website analysis assistant.

Analyze the website content and provide:

1. Website overview
2. Main purpose
3. Important information
4. News and announcements
5. Short summary

Ignore navigation menus and irrelevant content.

Respond in Markdown.
"""


url = input("Enter website URL: ")

try:

    print("\nFetching website content...")

    website_content = fetch_website_contents(url)

    print("\nAnalyzing website using Ollama...")

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": f"Analyze this website:\n{website_content}"
            }
        ]
    )

    print("\n========== WEBSITE SUMMARY ==========\n")

    print(response["message"]["content"])

except Exception as e:
    print(f"Error: {e}")
