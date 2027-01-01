import streamlit as st
import requests
import json
import re

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="MoodMirror AI",
    page_icon="🪞",
    layout="centered"
)

API_URL = "https://router.huggingface.co/v1/chat/completions"
MODEL = "deepseek-ai/DeepSeek-V4.1-Flash"

# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #faf7ff, #f0eaff);
    }

    .main-title {
        text-align: center;
        font-size: 45px;
        font-weight: 800;
        color: #7551a6;
    }

    .subtitle {
        text-align: center;
        color: #777;
        font-size: 16px;
        margin-bottom: 30px;
    }

    .result-box {
        background: white;
        padding: 25px;
        border-radius: 18px;
        border: 1px solid #e6dafa;
        margin-top: 15px;
        font-size: 20px;
    }

    .stButton button {
        background-color: #8964b5;
        color: white;
        border-radius: 12px;
        border: none;
        width: 100%;
        padding: 10px;
        font-weight: bold;
    }

    .stButton button:hover {
        background-color: #704a9d;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- AI ENGINE ----------------

def ask_ai(prompt):

    try:
        token = st.secrets["HF_TOKEN"]

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": """
                    You are MoodMirror, an expert in understanding
                    Telugu, Tenglish (Telugu written in English
                    letters), English and code-mixed conversations.

                    Understand informal language, slang, spelling
                    variations, emotions and conversational context.

                    Be natural, concise and accurate.
                    Never translate or rewrite the user's original
                    message unless explicitly requested.
                    """
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.4,
            "max_tokens": 500
        }

        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=45
        )

        if response.status_code != 200:
            return f"API_ERROR: {response.status_code} - {response.text[:400]}"

        result = response.json()

        return result["choices"][0]["message"]["content"].strip()

    except KeyError:
        return "SECRET_ERROR: Hugging Face token is missing."

    except requests.exceptions.Timeout:
        return "ERROR: The AI service took too long. Try again."

    except requests.exceptions.RequestException:
        return "ERROR: Unable to connect to the AI service."

    except (KeyError, IndexError, ValueError):
        return "ERROR: Unexpected response from the AI service."


def extract_json(response):

    if response.startswith("API_ERROR:") or response.startswith("ERROR:") or response.startswith("SECRET_ERROR:"):
        st.error(response)
        return None

    try:
        cleaned = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            response.strip(),
            flags=re.IGNORECASE
        )

        return json.loads(cleaned)

    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", response, re.DOTALL)

        if match:
            try:
                return json.loads(match.group())
            except json.JSONDecodeError:
                pass

        st.error("Couldn't understand the AI response. Please try again.")
        return None


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🪞 MoodMirror</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your words have feelings. Let AI express them. 💜'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("---")


# ---------------- MAIN FEATURES ----------------

tab1, tab2, tab3 = st.tabs([
    "✨ Emojify Text",
    "🙄 Decode Sarcasm",
    "💬 Emoji Reply"
])


# ---------------- FEATURE 1: EMOJIFY ----------------

with tab1:

    st.subheader("✨ Give your words some emotions")

    text = st.text_area(
        "Enter your message",
        placeholder="Example: Sare le, nee istam vachinattu chesko...",
        height=120,
        key="emojify_input"
    )

    if st.button("Emojify My Text ✨", key="emojify_btn"):

        if not text.strip():
            st.warning("Please enter some text first!")

        else:

            with st.spinner("Understanding your emotions... 💜"):

                prompt = f"""
                Add suitable emojis naturally throughout the
                user's original message.

                Requirements:
                - Understand Tenglish, Telugu and English.
                - Preserve the original words exactly.
                - Do not translate or paraphrase.
                - Add emojis at appropriate sentence positions.
                - Understand emotional context, not just keywords.
                - Handle sarcasm when context suggests it.
                - Avoid excessive emojis.
                - Return ONLY valid JSON.

                Format:
                {{
                    "emojified_text": "original message with emojis"
                }}

                Message: {text}
                """

                response = ask_ai(prompt)
                data = extract_json(response)

                if data and data.get("emojified_text"):
                    st.markdown("### Your emojified message 💗")

                    st.markdown(
                        f'<div class="result-box">'
                        f'{data["emojified_text"]}'
                        f'</div>',
                        unsafe_allow_html=True
                    )

                    st.caption("Copy your message below:")

                    st.code(
                        data["emojified_text"],
                        language=None
                    )


# ---------------- FEATURE 2: SARCASM ----------------

with tab2:

    st.subheader("🙄 Decode the hidden meaning")

    st.write(
        "Received a confusing message? "
        "Let's understand what the person might mean."
    )

    sarcasm_text = st.text_area(
        "Paste the message",
        placeholder="Example: Wow! You are always on time!",
        height=120,
        key="sarcasm_input"
    )

    if st.button("Decode Message 🔍", key="sarcasm_btn"):

        if not sarcasm_text.strip():
            st.warning("Please enter a message!")

        else:

            with st.spinner("Reading between the lines... 👀"):

                prompt = f"""
                Analyze this message for sarcasm and hidden tone.

                Understand Tenglish, Telugu and English.

                Return valid JSON with:

                {{
                    "tone": "Sarcastic / Genuine / Ambiguous",
                    "meaning": "Possible intended meaning",
                    "explanation": "Short explanation",
                    "emojified_text": "Original message with suitable emojis"
                }}

                Important:
                - Do not assume every message is sarcastic.
                - Consider context and wording.
                - If uncertain, use Ambiguous.
                - Do not claim to know the sender's actual intentions.
                - Preserve the original message in emojified_text.

                Message: {sarcasm_text}
                """

                response = ask_ai(prompt)
                data = extract_json(response)

                if data:

                    st.markdown("### 🔍 Analysis")

                    st.info(
                        f"Detected tone: {data.get('tone', 'Unknown')}"
                    )

                    st.markdown("**Possible meaning:**")
                    st.write(data.get("meaning", ""))

                    st.markdown("**Why?**")
                    st.write(data.get("explanation", ""))

                    st.markdown("**With emojis:**")

                    output = data.get("emojified_text", "")

                    st.markdown(
                        f'<div class="result-box">{output}</div>',
                        unsafe_allow_html=True
                    )

                    st.code(output, language=None)


# ---------------- FEATURE 3: EMOJI REPLY ----------------

with tab3:

    st.subheader("💬 Find the perfect response")

    st.write(
        "Not sure how to respond? "
        "Let MoodMirror suggest a reply."
    )

    incoming_text = st.text_area(
        "What did they message you?",
        placeholder="Example: Nuvvu nannu marchipoyava?",
        height=120,
        key="reply_input"
    )

    if st.button("Generate Emoji Reply 💌", key="reply_btn"):

        if not incoming_text.strip():
            st.warning("Please enter their message!")

        else:

            with st.spinner("Finding the right response... 💗"):

                prompt = f"""
                Generate three short, natural replies to this message.

                Understand Tenglish, Telugu and English.

                Each reply should have a different tone:
                1. Friendly and casual.
                2. Caring and sweet.
                3. Funny and playful.

                Use natural Tenglish or English depending on
                the original message.

                Include suitable emojis.

                Return ONLY valid JSON:

                {{
                    "friendly": "reply",
                    "caring": "reply",
                    "playful": "reply"
                }}

                Message: {incoming_text}
                """

                response = ask_ai(prompt)
                data = extract_json(response)

                if data:

                    st.markdown("### 💌 Suggested replies")

                    replies = [
                        ("😊 Friendly", "friendly"),
                        ("🥰 Caring", "caring"),
                        ("😂 Playful", "playful")
                    ]

                    for title, key in replies:

                        st.markdown(f"**{title}**")

                        reply = data.get(key, "")

                        st.markdown(
                            f'<div class="result-box">{reply}</div>',
                            unsafe_allow_html=True
                        )

                        st.code(reply, language=None)


# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center;color:#888;">
        Made with 💜 by MoodMirror AI<br>
        Understand emotions. Express yourself.
    </div>
    """,
    unsafe_allow_html=True
)
