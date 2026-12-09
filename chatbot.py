
print("================================")
print("     WELCOME TO AI CHATBOT")
print("================================")
print("You can chat with me.")
print("Type 'bye', 'exit' or 'quit' to stop.\n")

# Knowledge Base

responses = {
    # Greetings
    "hello": "Hi Tayybah! How can I help you?",
    "hi": "Hello! Nice to meet you.",
    "hey": "Hey! What's up?",
    "good morning": "Good morning! Have a wonderful day.",

    # Personal Questions
    "what is your name": "I am your AI Chatbot.",
    "who created you?": "I was created by Tayybah using Python.",
    "how are you?": "I'm doing great! Thanks for asking.",
    "how old are you": "I don't have an age. I'm a computer program.",

    # Artificial Intelligence
    "what is ai?": "AI stands for Artificial Intelligence. It allows machines to perform tasks that normally require human intelligence.",
    "what is machine learning?": "Machine Learning is a branch of AI that allows computers to learn from data.",
    "what is a chatbot": "A chatbot is a computer program that communicates with users through text or voice.",
    "can ai think": "AI can process information and make decisions, but it does not think exactly like humans.",
    "where is ai used?": "AI is used in healthcare, education, banking, transportation and many other fields.",

    # Python
    "what is python": "Python is a popular programming language known for its simple syntax.",
    "why use python": "Python is easy to learn and is used in web development, automation, data science and AI.",
    "what is a variable": "A variable is used to store data in a program.",
    "what is a loop": "A loop repeats a block of code multiple times.",
    "what is if else": "If-else statements help a program make decisions based on conditions.",

    # General Knowledge
    "what is the internet": "The internet is a global network that connects computers and devices.",
    "what is technology": "Technology is the use of scientific knowledge to solve problems and make life easier.",
    "what is a computer": "A computer is an electronic device that processes data and performs tasks.",
    "what is programming": "Programming is the process of writing instructions for computers.",

    # Fun Questions
    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
    "are you intelligent": "I can answer questions using the rules programmed by my creator.",
    "do you sleep?": "No! I'm always ready to chat.",
    "are you human": "No, I'm a chatbot created using Python.",
    "what is your favorite color": "I like blue! It reminds me of technology.",

    # Appreciation
    "thank you": "You're welcome! Happy to help.",
    "thanks": "Anytime! Keep learning.",

    # Exit
    "goodbye!": "Goodbye Tayybah! Have a wonderful day."
}


# Continuous Input Loop
while True:

    # Take and clean user input
    user_input = input("Tayybah: ").lower().strip()

    # Exit Strategy
    if user_input in ["bye", "exit", "quit"]:
        print("Chatbot: Goodbye! Have a nice day.")
        break

    # Generate Response
    reply = responses.get(
        user_input,
        "I'm sorry, I do not understand. Please try another question."
    )

    print("Chatbot:", reply)
