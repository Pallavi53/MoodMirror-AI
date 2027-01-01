# 🪞 MoodMirror AI

### Your words have feelings. Let AI express them. 💜

MoodMirror AI is an AI-powered text enhancement application that understands conversational emotions and adds appropriate emojis to messages.

Designed especially for **Tenglish (Telugu + English), Telugu and English conversations**, MoodMirror helps users express emotions through emojis, understand sarcastic messages and generate natural emoji-based replies.

Whether you're expressing happiness, affection, frustration or sarcasm, MoodMirror makes your messages more expressive!

---

## ✨ Features

### 1. 💗 Emojify Text
- Automatically adds suitable emojis to text.
- Supports Tenglish, Telugu and English.
- Understands conversational context and emotional tone.
- Preserves the original message without translating or rewriting it.
- Provides an emoji-enhanced version ready to copy.

### 2. 🙄 Decode Sarcasm
- Analyses messages for possible sarcasm and hidden meanings.
- Identifies sarcastic, genuine and ambiguous tones.
- Provides possible interpretations of confusing messages.
- Adds suitable emojis to communicate the detected tone.
- Helps users understand context-dependent expressions.

### 3. 💬 Emoji Reply Generator
- Generates three different response styles.
- Friendly and casual replies.
- Caring and sweet replies.
- Funny and playful replies.
- Includes suitable emojis in suggested responses.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web application interface |
| Google Gemini API | AI-powered language understanding |
| Requests | API communication |
| HTML & CSS | Interface styling |
| GitHub | Version control |
| Streamlit Community Cloud | Application deployment |

---

## 🏗️ Project Structure

```text
MoodMirror-AI/
│
├── app.py
│   └── Main application and AI integration
│
├── requirements.txt
│   └── Python dependencies
│
├── README.md
│   └── Project documentation
│
└── .gitignore
    └── Files excluded from version control
```

---

## ⚙️ How It Works

1. The user enters a message in Tenglish, Telugu or English.
2. MoodMirror sends the message to the Gemini API.
3. The AI analyses the conversational context and emotional tone.
4. The application processes the generated response.
5. The user receives an emoji-enhanced message, sarcasm interpretation or suggested reply.

---

## 🚀 Getting Started

### Prerequisites

- GitHub account
- Google AI Studio API key
- Streamlit Community Cloud account

### Installation

Clone the repository:

```bash
git clone https://github.com/Pallavi53/MoodMirror-AI.git
```

Navigate to the project directory:

```bash
cd MoodMirror-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Configure API Key

Create a `.streamlit/secrets.toml` file:

```toml
GEMINI_API_KEY = "your_api_key_here"
```

Never upload your API key to GitHub.

### Run the Application

```bash
streamlit run app.py
```

---

## 🌐 Deployment

MoodMirror AI is designed for deployment using Streamlit Community Cloud.

Deployment steps:

1. Push the project to GitHub.
2. Open Streamlit Community Cloud.
3. Connect your GitHub repository.
4. Select `app.py` as the main application file.
5. Add your Gemini API key under Streamlit Secrets.
6. Deploy the application.

---

## 💡 Example Usage

| Input Message | Example Emojified Output |
|---|---|
| Nuvvu naaku chala istam | Nuvvu naaku chala istam 🥰❤️ |
| Sare le, nee istam | Sare le, nee istam 😒🙄 |
| Finally vachav ra! | Finally vachav ra! 😭😂 |
| Naaku chala badhaga undhi | Naaku chala badhaga undhi 😔💔 |
| Wow! Super timing! | Wow! Super timing! 🙄👏 |

*Outputs are illustrative examples. Actual results depend on the AI's interpretation.*

---

## 🔮 Future Enhancements

- Improved Tenglish and regional-language understanding.
- Better sarcasm and contextual emotion recognition.
- Support for additional Indian languages.
- Customizable emoji styles.
- Conversation-aware emoji suggestions.
- Improved handling of mixed emotions.

---

## ⚠️ Limitations

- Sarcasm detection is context-dependent and may not always be accurate.
- Tenglish spelling and slang can vary between users.
- AI-generated interpretations may occasionally differ from the sender's intended meaning.
- API availability and usage depend on the provider's rate limits and access policies.

---

## 👩‍💻 Author

**Neeli Pallavi**

- GitHub: [@Pallavi53](https://github.com/Pallavi53)
- direct link: (https://moodmirror-ai.streamlit.app/)

---

### 💜 MoodMirror AI

**Understand emotions. Express yourself.**

Made with 💜 and a little AI magic.
