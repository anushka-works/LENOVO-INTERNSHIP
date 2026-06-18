print("=== AI Career Guidance Chatbot ===")
print("Type 'exit' to quit.\n")

while True:
    user = input("You: ").lower()

    if "ai" in user:
        print("Bot: Learn Python, Machine Learning, Deep Learning, and work on AI projects.\n")

    elif "data science" in user:
        print("Bot: Learn Python, Statistics, SQL, Power BI, and Machine Learning.\n")

    elif "internship" in user:
        print("Bot: Build projects, create a resume, and apply on LinkedIn and Internshala.\n")

    elif "python" in user:
        print("Bot: Start with Python basics, OOP, data structures, and projects.\n")

    elif user == "exit":
        print("Bot: Thank you for using AI Career Guidance Chatbot!")
        break

    else:
        print("Bot: Please ask about AI, Python, Data Science, or internships.\n")
