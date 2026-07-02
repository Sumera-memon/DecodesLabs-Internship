# 🌿 SumeraBot — Rule-Based AI Chatbot

> **DecodeLabs Industrial Training | Batch 2026 | Project 1**

![Python](https://img.shields.io/badge/Python-3.14-blue?style=flat-square&logo=python)
![HTML](https://img.shields.io/badge/HTML5-Frontend-orange?style=flat-square&logo=html5)
![CSS](https://img.shields.io/badge/CSS3-Styled-blue?style=flat-square&logo=css3)
![JavaScript](https://img.shields.io/badge/JavaScript-Logic-yellow?style=flat-square&logo=javascript)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=flat-square)

---

## 📌 Project Overview

**SumeraBot** is a fully functional **Rule-Based AI Chatbot** built as Project 1 of the DecodeLabs Artificial Intelligence Industrial Training Program (Batch 2026). This project demonstrates the foundational concepts of AI — specifically **control flow, decision-making logic, and the IPO (Input-Process-Output) model** — without using any machine learning or neural networks.

The chatbot is capable of holding natural, friendly, and professional conversations across a wide range of topics including technology, games, art, motivation, jokes, fun facts, sports, food, and more.

---

## 🎯 Project Goal

> *"Before you build systems that learn on their own, you must master the art of teaching a machine through explicit instructions."*
> — DecodeLabs Architecture Briefing, Module 01

The goal of this project is to:
- Build a **deterministic chatbot** that responds to predefined user inputs
- Implement the **IPO Model**: Input → Process → Output
- Use a **Python dictionary (Hash Map)** for O(1) response lookup instead of slow if-elif ladders
- Create a **professional frontend interface** with a sidebar, suggestion cards, and real-time chat UI

---

## ✨ Features

### 🤖 Core Chatbot Features
- ✅ Rule-based response engine using Python dictionary (Hash Map)
- ✅ Smart keyword matching — handles typos, variations, and different phrasings
- ✅ Input sanitization — converts to lowercase, removes punctuation automatically
- ✅ Continuous `while True` loop — keeps chatting until user says exit
- ✅ Clean exit strategy — responds gracefully to exit/quit/bye commands
- ✅ Fallback response for unknown inputs

### 🌿 Frontend Features
- ✅ Beautiful **light mint green** themed UI
- ✅ **Times New Roman** font throughout
- ✅ **Left sidebar** with New Chat button and Recent Chats history
- ✅ **User profile section** at bottom left (email hidden, shows on hover)
- ✅ **Welcome screen** with 6 suggestion cards (like ChatGPT)
- ✅ **Quick-reply chips** below the input bar
- ✅ **Typing animation** (three bouncing dots) while bot is thinking
- ✅ **Smooth message animations** — messages fade in from bottom
- ✅ **Online status indicator** with pulsing green dot
- ✅ Input bar always fixed at bottom of screen
- ✅ Recent Chats sidebar updates automatically with every message
- ✅ New Chat button resets the conversation and brings back welcome screen

### 💬 Topics SumeraBot Can Discuss
| Category | Examples |
|---|---|
| 😄 Jokes & Humor | Funny jokes, dad jokes, programmer jokes, puns |
| 💪 Motivation | Feeling tired, failed exam, stress, anxiety, success |
| 🎮 Games | Minecraft, GTA, Fortnite, PUBG, Free Fire, PS5, Xbox |
| 🎨 Art & Creativity | Drawing tips, painting, digital art, photography |
| 🎵 Music & Dance | Song recommendations, music genres, dancing |
| 🍕 Food | Biryani, pizza, chocolate, hunger |
| ⚽ Sports | Cricket, football, basketball |
| 🌟 Fun Facts | Space, science, history, random cool facts |
| ✈️ Travel | Dream destinations, travel recommendations |
| 🤖 AI & Tech | AI, ML, Deep Learning, Python, HTML, CSS, JavaScript |
| 💬 Casual Chat | Greetings, how are you, feelings, philosophy |
| 🌍 General Knowledge | Internet, cloud, blockchain, cybersecurity, APIs |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| **Python 3.14** | Backend chatbot logic (`Sumerachatbot.py`) |
| **HTML5** | Frontend structure (`index.html`) |
| **CSS3** | Styling, animations, layout, color theme |
| **JavaScript (Vanilla)** | Smart matching engine, chat logic, DOM updates |

> ⚠️ No external libraries, no frameworks, no npm packages — this project runs with **zero dependencies**.

---

## 📁 Project Structure

```
project 1/
│
├── Sumerachatbot.py       # Python terminal chatbot (IPO model)
├── index.html             # Frontend chatbot UI (open in browser)
└── README.md              # This file
```

---

## 🚀 How to Run

### Option 1 — Run the Python Terminal Chatbot

1. Make sure Python is installed on your computer
2. Open **VS Code** and open the `project 1` folder
3. Open the terminal (`Ctrl + ~`)
4. Type the following command and press Enter:

```bash
python Sumerachatbot.py
```

5. The chatbot will start in your terminal:

```
=======================================================
  SumeraBot — Rule-Based AI Chatbot | DecodeLabs 2026
=======================================================
  Type 'help' for commands. Type 'exit' to quit.

You:
```

6. Type any message and press **Enter** to chat
7. Type `exit` to stop the chatbot

---

### Option 2 — Run the Frontend UI

1. Locate `index.html` in your project folder
2. **Double-click** the file — it opens in your browser automatically
3. The full chatbot UI will load instantly — no server needed!

---

## 🧠 How It Works — The Architecture

### IPO Model (Input → Process → Output)

```
User types message
        ↓
PHASE 1 — INPUT & SANITIZATION
  raw_input → .lower() → .strip() → remove punctuation
        ↓
PHASE 2 — PROCESS (Smart Keyword Matching)
  Check if cleaned input CONTAINS any known keyword
  knowledgeBase.get(keyword) → O(1) dictionary lookup
        ↓
PHASE 3 — OUTPUT
  Display bot reply with typing animation
        ↓
Loop back to Phase 1 (while True)
```

### Why Dictionary Instead of If-Elif?

| Method | Speed | Scalability | Maintainability |
|---|---|---|---|
| If-Elif Ladder | O(n) — slow | Poor | Hard |
| Dictionary / Hash Map | O(1) — instant | Excellent | Easy |

### Smart Keyword Matching

Instead of requiring exact matches, SumeraBot checks if the user's input **contains** any keyword. This means:

```
"thank you"  ✅
"thankyou"   ✅
"thanks"     ✅
"THANKS"     ✅
"thx"        ✅
"ty"         ✅
```

All of the above trigger the same response — no more "I don't understand" for simple typos!

---

## 📸 Project Highlights

- **Zero hallucination risk** — every response is 100% hard-coded and predictable
- **Fully deterministic** — the same input always gives the same output
- **White box system** — every decision is traceable and explainable
- **Professional UI** — looks and feels like a real AI product
- **Friendly personality** — SumeraBot talks warmly and naturally, not like a robot

---

## 🎓 Skills Demonstrated

- ✅ Python programming — functions, dictionaries, loops, conditionals
- ✅ Control flow and decision-making logic
- ✅ IPO Model implementation
- ✅ Hash Map / Dictionary data structure (O(1) lookup)
- ✅ Input sanitization and normalization
- ✅ Frontend web development — HTML, CSS, JavaScript
- ✅ DOM manipulation and event handling
- ✅ UI/UX design — animations, responsive layout, color theming
- ✅ Software architecture — clean, modular, readable code

---

## 👩‍💻 Author

**Sumera**
AI Engineering Intern — DecodeLabs Batch 2026
Industrial Training Project 1 — Rule-Based AI Chatbot

---

## 🏢 About DecodeLabs

DecodeLabs is an AI training organization based in Greater Lucknow, India, dedicated to training the next generation of AI engineers through hands-on industrial projects.

🌐 [www.decodelabs.tech](http://www.decodelabs.tech)
📧 decodelabs.tech@gmail.com

---

## 📄 License

This project was built as part of the DecodeLabs Industrial Training Program.
© 2026 DecodeLabs — All Rights Reserved.

---

> *"An LLM without rules is a hallucination engine. Today, we build the skeleton that holds the intelligence."*
> — DecodeLabs, Project 1 Briefing
