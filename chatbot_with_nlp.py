import nltk
from nltk.chat.util import Chat, reflections
from colorama import init, Fore, Style
import random

# Initialize colorama
init(autoreset=True)

# Define chatbot pairs
pairs = [
    ["hi", [
        "Hey there! Kaise ho? 😎",
        "Hello! Kaise chal raha hai? 🌟",
        "Hi! Ready for some Python magic? ✨"
    ]],
    ["(.*) your name", [
        "Main ek Python chatbot hoon — bana tumhare code se 😎",
        "Mera naam Python Bot hai! 🤖",
        "Main tumhara friendly chatbot hoon! 😊"
    ]],
    ["bye", [
        "Bye bye! Milte hain next chat me. 👋",
        "Chalo phir! Agle reel me milte hain 🚀",
        "See you! Tab tak Python practice karte raho 😎"
    ]],
    ["tell me a joke", [
        "Why did the Python programmer quit? He didn't get arrays! 😂",
        "Why do Python programmers prefer dark mode? Because light attracts bugs! 🐛",
        "Python joke: 'I tried to catch an exception, but it ran away!' 😆"
    ]],
    ["fun fact", [
        "Did you know Python was named after Monty Python? 😆",
        "Python was released in 1991! Time flies 🕒",
        "Python is used in AI, web dev, game dev & more! 🚀"
    ]],
    # AI/OpenAI suspense question
    [
        "(.*)(how|can|should|will)(.*)(include|add|use|connect|integrate)(.*)(openai|chatgpt|ai)(.*)(answer|reply|respond|questions)?.*",
        [
            "Areee! 😍 OpenAI se bot ko super smart bana denge — Part 2 mein full magic dikhayenge! 🚀",
            "Haha! 🤖 OpenAI integration? Ye toh Part 2 ka surprise hai 😎 — stay tuned!",
            "Oh yes! AI power ka twist Part 2 mein milega! 💡 Tabhi chatbot boss banega 😏"
        ]
    ],
]

# Fallback fun responses
fallback_responses = [
    "Hmm… thoda confuse ho gaya 🤔, dobara try karo!",
    "Oops! 😵 Samajh nahi aaya, aur ek baar bolo?",
    "Hehe 😏 thoda tricky question hai, repeat karo na!",
    "😅 Can you explain again? I didn't understand."
]

# Create chatbot
chatbot = Chat(pairs, reflections)

# Run chatbot
print(Fore.GREEN + "🤖 Python Chatbot Ready! (Type 'quit' to exit)\n")

while True:
    user_input = input(Fore.CYAN + "You: " + Style.RESET_ALL).strip()
    if not user_input:
        continue
    if user_input.lower() in ["quit", "exit"]:
        print(Fore.GREEN + "Bot: 👋 Bye! Chat karna accha laga 😎")
        break

    # Try to get a response
    response = chatbot.respond(user_input)

    if response:
        # Pick random if multiple replies
        if isinstance(response, list):
            print(Fore.GREEN + "Bot: " + random.choice(response))
        else:
            print(Fore.GREEN + "Bot: " + response)
    else:
        # Fallback for unmatched input
        print(Fore.YELLOW + "Bot: " + random.choice(fallback_responses))
