# Prompt Style 1: Direct Q&A
question_1 = "What is a variable in Python?"
prompt_1 = f"Q: {question_1}\nA:"

# Prompt Style 2: Conversational
prompt_2 = f"You are a friendly Python teacher. Explain this to a beginner: {question_1}"

# Prompt Style 3: Structured
prompt_3 = f"Define a variable in Python. List 2 examples and 1 common mistake beginners make."

# Print all prompts
print("Direct Q&A Prompt:\n", prompt_1)
print("\nConversational Prompt:\n", prompt_2)
print("\nStructured Prompt:\n", prompt_3)
questions = [
    "What is a variable in Python?",
    "How do you write a for loop?",
    "What is a function?",
    "What is the difference between a list and a tuple?",
    "How do you handle errors in Python?"
]

for question in questions:
    print("\n==============================")
    print("Question:", question)

    # Prompt Style 1: Direct Q&A
    prompt_1 = f"Q: {question}\nA:"
    print("\nDirect Q&A Prompt:\n", prompt_1)

    # Prompt Style 2: Conversational
    prompt_2 = f"You are a friendly Python teacher. Explain this to a beginner: {question}"
    print("\nConversational Prompt:\n", prompt_2)

    # Prompt Style 3: Structured
    prompt_3 = f"Define: {question}. Give 2 examples and 1 common mistake."
    print("\nStructured Prompt:\n", prompt_3)