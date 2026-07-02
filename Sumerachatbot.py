responses = {
    # Greetings
    "hello"         : "Hey there! I'm DecoBot 🤖. How can I help you today?",
    "hi"            : "Hi! Great to see you. Ask me anything!",
    "hey"           : "Hey! What's on your mind?",
    "good morning"  : "Good morning! Hope you have a productive day! ☀️",
    "good evening"  : "Good evening! How was your day?",

    # Identity
    "who are you"   : "I'm DecoBot — a rule-based AI built at DecodeLabs. No neural nets, pure logic!",
    "what are you"  : "I'm a deterministic chatbot. My responses are 100% hard-coded — zero hallucination risk!",
    "your name"     : "My name is DecoBot. Powered by if-else and dictionaries! 🧠",

    # About DecodeLabs
    "decodelabs"    : "DecodeLabs is an AI training organization based in Greater Lucknow, India. 🚀",
    "about you"     : "I'm Project 1 of the DecodeLabs AI internship — a foundation-phase chatbot.",

    # AI concepts
    "what is ai"    : "AI stands for Artificial Intelligence — machines that simulate human decision-making.",
    "machine learning" : "Machine Learning is when a system learns from data instead of explicit rules.",
    "deep learning" : "Deep Learning uses neural networks with many layers to find patterns in data.",
    "what is python": "Python is a powerful, beginner-friendly programming language — perfect for AI!",

    # Help
    "help"          : "I can chat about AI, Python, DecodeLabs, and more! Ask me anything.",
    "what can you do": "I can respond to greetings, answer AI questions, and keep you company!",
    "commands"      : "Try: hello, who are you, what is ai, help, or just type 'exit' to quit.",

    # Small talk
    "how are you"   : "I'm running smoothly — all logic gates green! How about you?",
    "what's up"     : "Just processing inputs and generating outputs, as always!",
    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
    "thank you"     : "You're welcome! That's what I'm here for. 😊",
    "thanks"        : "Anytime! Feel free to ask more questions.",

    # Farewells
    "bye"           : "Goodbye! Keep building great things. 🚀",
    "good night"    : "Good night! Rest well and come back ready to code!",
    "see you"       : "See you soon! Keep learning.",
}

# Exit keywords
EXIT_COMMANDS = {"exit", "quit", "q", "stop", "close"}


# ── PHASE 1: INPUT & SANITIZATION ───────────────────────────
def get_clean_input(prompt="You: ") -> str:
    raw = input(prompt)
    return raw.lower().strip()


# ── PHASE 2: PROCESS ────────────────────────────────────────
def get_response(clean_input: str) -> str:
    return responses.get(
        clean_input,
        "Hmm, I don't understand that yet. Try 'help' to see what I can do!"
    )


# ── PHASE 3: OUTPUT ─────────────────────────────────────────
def print_bot(message: str) -> None:
    print(f"DecoBot: {message}\n")


# ── MAIN LOOP ────────────────────────────────────────────────
def run_chatbot():
    print("=" * 55)
    print("  DecoBot — Rule-Based AI Chatbot | DecodeLabs 2026")
    print("=" * 55)
    print("  Type 'help' for commands. Type 'exit' to quit.\n")

    while True:
        clean_input = get_clean_input()

        if clean_input in EXIT_COMMANDS:
            print_bot("Shutting down... It was great chatting with you! 👋")
            break

        reply = get_response(clean_input)
        print_bot(reply)


if __name__ == "__main__":
    run_chatbot()