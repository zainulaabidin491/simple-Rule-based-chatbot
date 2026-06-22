print("=" * 50)
print("🤖 Welcome to DecodeBot")
print("Your AI Internship Assistant")
print("Type 'bye' to exit.")
print("=" * 50)

responses = {
    "hello": "Hello, future AI Engineer! 👋",
    "hi": "Hi there! Ready to learn AI today?",
    "how are you": "I am operating perfectly. Thanks for asking!",
    "your name": "I am DecodeBot, your AI internship assistant.",
    "who created you": "I was created by an AI intern using Python.",
    "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
    "python": "Python is one of the most popular programming languages for AI and Machine Learning.",
    "machine learning": "Machine Learning allows systems to learn patterns from data.",
    "career": "Practice Python, Data Structures, Machine Learning, and build projects.",
    "help": """I can answer:
- hello
- ai
- python
- machine learning
- career
- your name
- who created you
- bye""",
    "thanks": "You're welcome! 😊",
    "bye": "Goodbye! Keep learning and building amazing AI projects. 🚀"
}

while True:
    user_input = input("\nYou: ").lower().strip()

    if user_input == "bye":
        print("DecodeBot:", responses["bye"])
        break

    reply = responses.get(
        user_input,
        "🤔 I don't know that yet. Try asking about AI, Python, Machine Learning, or Career."
    )

    print("DecodeBot:", reply)