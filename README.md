# 🌿 AI Buddy Chat (Flask & Arduino Integration)

An automated chat system (AI Buddy) built with **Python Flask** and the **Google Gemini API**, integrated with **Arduino** via USB Serial to display real-time mood indicators based on the conversation context.

---

## 🛠️ Key Features
- 🤖 **AI Gemini Integration:** Powered by Google Gemini (`gemini-model`) to reply naturally and friendly in Lao.
- 🎯 **JSON Structured Output:** Forces the AI to respond in a structured JSON format containing both the chat response (`chat_reply`) and the mood code (`mood_code`).
- 🔌 **Arduino Hardware Sync:** Sends mood codes (`1`–`4`) to an Arduino via Serial Port (`COM8`) to control external hardware (e.g., LEDs, servos, or LCDs).
- 💻 **Web Frontend:** A beautifully designed web interface supporting the Lao language (Noto Sans Lao font) complete with a cover page.

---

## 📂 Project Structure
```text
your-project-folder/
│
├── app.py                 # Backend system (Flask Server & Serial Communication)
├── config.py              # Stores API Key (GEMINI_API_KEY)
├── templates/
│   └── index.html         # Web UI (Chat Interface & Cover Page)
├── static/
│   ├── style.css          # Frontend styling (CSS)
│   └── script.js          # Handles client-side messaging (JavaScript)
└── README.md              # Project documentation

## How to start
-> python app.py