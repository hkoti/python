import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_paragraph(topic):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",   # Free, fast, excellent
        messages=[
            {"role": "system", "content": "You are a helpful writing assistant."},
            {"role": "user", "content": f"Write a clear, well-structured paragraph about: {topic}"}
        ],
        temperature=0.5,
        max_tokens=300
    )

    return response.choices[0].message.content


# ---- main ----
user_topic = input("Enter a topic: ")
result = generate_paragraph(user_topic)

print("\nGenerated paragraph:\n")
print(result)
