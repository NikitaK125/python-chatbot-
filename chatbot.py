import random
import datetime

# ─── Response Data ───────────────────────────────────────────────────────────

responses = {
    "greetings": {
        "keywords": ["hello", "hi", "hey", "howdy", "sup", "greetings"],
        "replies": [
            "Hey there! 👋 How can I help you today?",
            "Hi! Great to see you. What's on your mind?",
            "Hello! I'm your friendly chatbot. Ask me anything!",
        ],
    },
    "farewell": {
        "keywords": ["bye", "goodbye", "see you", "later", "exit", "quit"],
        "replies": [
            "Goodbye! Have a great day! 👋",
            "See you later! Take care! 😊",
            "Bye! It was nice chatting with you!",
        ],
    },
    "how_are_you": {
        "keywords": ["how are you", "how r you", "how do you do", "how's it going", "what's up"],
        "replies": [
            "I'm doing great, thanks for asking! 😄 How about you?",
            "Feeling fantastic! I'm just a bot, but I love chatting! 🤖",
            "All good on my end! What can I do for you?",
        ],
    },
    "name": {
        "keywords": ["your name", "who are you", "what are you", "what's your name"],
        "replies": [
            "I'm PyBot 🤖 — a simple chatbot built with Python!",
            "My name is PyBot! Nice to meet you 😊",
            "Call me PyBot! I was made using Python.",
        ],
    },
    "time": {
        "keywords": ["time", "what time", "current time"],
        "replies": ["__TIME__"],
    },
    "date": {
        "keywords": ["date", "what date", "today", "day"],
        "replies": ["__DATE__"],
    },
    "joke": {
        "keywords": ["joke", "funny", "laugh", "humor", "tell me a joke"],
        "replies": [
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
            "Why did the Python developer go broke? Because he kept using all his cache! 💸",
            "What do you call a snake that's exactly 3.14 meters long? A π-thon! 🐍",
            "Why don't scientists trust atoms? Because they make up everything! 😄",
        ],
    },
    "help": {
        "keywords": ["help", "what can you do", "commands", "features"],
        "replies": [
            (
                "I can help you with:\n"
                "  💬 General chat\n"
                "  🕐 Tell you the current time\n"
                "  📅 Tell you today's date\n"
                "  😄 Share a joke\n"
                "  👋 Say hello/goodbye\n"
                "Just type naturally and I'll do my best!"
            )
        ],
    },
    "thanks": {
        "keywords": ["thanks", "thank you", "appreciate", "cheers"],
        "replies": [
            "You're welcome! 😊",
            "Anytime! Happy to help! 🎉",
            "No problem at all! Let me know if you need anything else.",
        ],
    },
}

default_replies = [
    "Hmm, I'm not sure about that. Try asking something else! 🤔",
    "I didn't quite catch that. Can you rephrase? 💭",
    "Interesting! But I don't have an answer for that yet. Try 'help' to see what I can do!",
    "That's beyond my knowledge for now! I'm still learning 🌱",
]


# ─── Core Logic ──────────────────────────────────────────────────────────────

def get_response(user_input: str) -> str:
    text = user_input.lower().strip()

    for category, data in responses.items():
        for keyword in data["keywords"]:
            if keyword in text:
                reply = random.choice(data["replies"])

                # Dynamic replacements
                if reply == "__TIME__":
                    now = datetime.datetime.now().strftime("%I:%M %p")
                    return f"🕐 The current time is {now}"
                if reply == "__DATE__":
                    today = datetime.datetime.now().strftime("%A, %B %d, %Y")
                    return f"📅 Today is {today}"

                return reply

    return random.choice(default_replies)


def run_chatbot():
    print("=" * 50)
    print("       Welcome to PyBot 🤖")
    print("  A simple Python AI Chatbot")
    print("  Type 'quit' or 'bye' to exit")
    print("=" * 50)
    print()

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            response = get_response(user_input)
            print(f"PyBot: {response}")
            print()

            # Exit condition
            if any(word in user_input.lower() for word in ["bye", "quit", "exit", "goodbye"]):
                break

        except KeyboardInterrupt:
            print("\nPyBot: Goodbye! 👋")
            break


# ─── Entry Point ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    run_chatbot()
