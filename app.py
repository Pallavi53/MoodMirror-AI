import streamlit as st
import requests
import json
import re
import html
# =====================================================
# CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="MoodMirror AI",
    page_icon="🪞",
    layout="centered"
)

API_URL = (
    "https://generativelanguage.googleapis.com/"
    "v1beta/models/gemini-3.5-flash-lite:generateContent"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #faf7ff, #f1eaff);
}

.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: 800;
    color: #7952a5;
}

.subtitle {
    text-align: center;
    color: #777;
    font-size: 16px;
    margin-bottom: 25px;
}

.result-box {
    background: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #e5d8f5;
    font-size: 19px;
    color: #49365e;
    margin: 15px 0;
}

.stButton button {
    background-color: #8964b5;
    color: white;
    border-radius: 12px;
    border: none;
    width: 100%;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #704a9d;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# GEMINI AI ENGINE
# =====================================================

def ask_ai(prompt):

    try:
        api_key = st.secrets["GEMINI_API_KEY"]

    except KeyError:
        return None, "Gemini API key is missing."

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    }

    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [
                    {"text": prompt}
                ]
            }
        ],
        "generationConfig": {
            "responseMimeType": "application/json",
            "maxOutputTokens": 700
        }
    }

    try:

        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=45
        )

        if response.status_code == 429:
            return None, "API quota exceeded. Please try again later."

        if response.status_code == 403:
            return None, "API access denied. Check your API key and project eligibility."

        if response.status_code == 400:
            return None, "Invalid API request. Please check the model configuration."

        if response.status_code == 404:
            return None, "Model not found. Check the configured Gemini model."

        if response.status_code != 200:
            return None, f"Gemini API error: {response.status_code} - {response.text[:300]}"

        result = response.json()

        candidates = result.get("candidates", [])

        if not candidates:
            return None, "Gemini returned no response. Please try again."

        parts = candidates[0].get("content", {}).get("parts", [])

        if not parts:
            return None, "Empty AI response."

        return parts[0].get("text", ""), None

    except requests.exceptions.Timeout:
        return None, "Request timed out. Please try again."

    except requests.exceptions.RequestException:
        return None, "Unable to connect to Gemini."

    except (ValueError, KeyError, IndexError):
        return None, "Unexpected response from Gemini."


# =====================================================
# JSON RESPONSE HANDLER
# =====================================================

def parse_response(response):

    if not response:
        st.error("No response received.")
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

        match = re.search(
            r"\{.*\}",
            response,
            re.DOTALL
        )

        if match:
            try:
                return json.loads(match.group())
            except json.JSONDecodeError:
                pass

        st.error("Unable to process AI response. Please try again.")
        return None


# =====================================================
# DISPLAY RESULT
# =====================================================


def display_result(text):

    if not isinstance(text, str) or not text.strip():
        st.error("The AI did not generate a valid message.")
        return

    st.markdown("### ✨ Your result")

    safe_text = html.escape(text)

    st.markdown(
        f"""
        <div style="
            background-color: white;
            padding: 22px;
            border-radius: 16px;
            border: 1px solid #e5d8f5;
            font-size: 19px;
            color: #49365e;
            margin: 15px 0;
            line-height: 1.6;
            overflow-wrap: anywhere;
        ">
            {safe_text}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption("📋 Copy your message:")

    st.code(text, language=None)




# =====================================================
# HEADER
# =====================================================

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


# =====================================================
# APPLICATION TABS
# =====================================================

tab1, tab2, tab3 = st.tabs([
    "✨ Emojify Text",
    "🙄 Decode Sarcasm",
    "💬 Emoji Reply"
])


# =====================================================
# FEATURE 1: EMOJIFY TEXT
# =====================================================

with tab1:

    st.subheader("✨ Add emotions to your messages")

    st.write(
        "Type anything in Telugu, Tenglish or English. "
        "MoodMirror will add suitable emojis without "
        "changing your original words."
    )

    text = st.text_area(
        "Your message",
        placeholder="Sare le, nee istam vachinattu chesko...",
        height=130,
        key="emojify_input"
    )

    if st.button("Emojify My Text ✨", key="emojify_btn"):

        if not text.strip():

            st.warning("Please enter a message first!")

        else:

            prompt = f"""
You are MoodMirror, an intelligent multilingual emoji assistant.

Your job is to add appropriate emojis to the user's original message.

LANGUAGE SUPPORT:
- Telugu
- Tenglish (Telugu written using English letters)
- English
- Mixed Telugu-English conversations.

RULES:
1. Preserve the original message EXACTLY.
2. Never translate or paraphrase.
3. Understand the emotional meaning and conversational context.
4. Recognize affection, happiness, sadness, anger, frustration,
   excitement, disappointment, teasing and sarcasm.
5. Place emojis naturally throughout the message.
6. Avoid excessive emojis.
7. Do not explain anything.
8. Return valid JSON only.

JSON FORMAT:
{{
    "emojified_text": "original message with suitable emojis"
}}

USER MESSAGE:
{text}
"""

            with st.spinner("Understanding your emotions... 💜"):

                response, error = ask_ai(prompt)

                if error:
                    st.error(error)

                else:

                    data = parse_response(response)

                    if data:
                        display_result(
                            data.get("emojified_text", "")
                        )


# =====================================================
# FEATURE 2: DECODE SARCASM
# =====================================================

with tab2:

    st.subheader("🙄 Decode the hidden meaning")

    st.write(
        "Received a confusing message? "
        "Let's understand its possible underlying tone."
    )

    sarcasm_text = st.text_area(
        "Paste the message",
        placeholder="Wow! You are always on time!",
        height=130,
        key="sarcasm_input"
    )

    if st.button("Decode Message 🔍", key="sarcasm_btn"):

        if not sarcasm_text.strip():

            st.warning("Please enter a message!")

        else:

            prompt = f"""
You are an expert conversational tone analyzer.

Analyze the following message.

Understand:
- Tenglish
- Telugu
- English
- Informal conversations
- Sarcasm
- Teasing
- Passive aggression
- Genuine emotions.

Return JSON ONLY:

{{
    "tone": "Sarcastic / Genuine / Ambiguous",
    "meaning": "Possible intended meaning",
    "explanation": "Short explanation",
    "emojified_text": "Original message with suitable emojis"
}}

IMPORTANT:
1. Do not assume every message is sarcastic.
2. Consider the linguistic and emotional context.
3. If the intention is unclear, choose Ambiguous.
4. Never claim to know the sender's actual intention.
5. Preserve the original message in emojified_text.
6. Keep explanations short.

MESSAGE:
{sarcasm_text}
"""

            with st.spinner("Reading between the lines... 👀"):

                response, error = ask_ai(prompt)

                if error:
                    st.error(error)

                else:

                    data = parse_response(response)

                    if data:

                        st.markdown("### 🔍 Message Analysis")

                        tone = data.get("tone", "Unknown")

                        st.info(f"Detected tone: {tone}")

                        st.markdown("**Possible meaning:**")

                        st.write(data.get("meaning", ""))

                        st.markdown("**Why this interpretation?**")

                        st.write(data.get("explanation", ""))

                        st.markdown("**Emojified message:**")

                        display_result(
                            data.get("emojified_text", "")
                        )


# =====================================================
# FEATURE 3: EMOJI REPLY GENERATOR
# =====================================================

with tab3:

    st.subheader("💬 Find the perfect response")

    st.write(
        "Not sure how to reply? "
        "Let MoodMirror help you express yourself."
    )

    incoming_text = st.text_area(
        "What did they message you?",
        placeholder="Nuvvu nannu marchipoyava?",
        height=130,
        key="reply_input"
    )

    if st.button("Generate Emoji Reply 💌", key="reply_btn"):

        if not incoming_text.strip():

            st.warning("Please enter their message!")

        else:

            prompt = f"""
You are MoodMirror, a friendly conversational reply assistant.

Understand Tenglish, Telugu and English.

Generate three natural replies to the message.

Each reply must have a different personality:

1. Friendly and casual.
2. Caring and sweet.
3. Funny and playful.

RULES:
- Match the language of the original message.
- Use natural conversational Tenglish when appropriate.
- Keep replies short.
- Add suitable emojis.
- Make replies sound human and natural.
- Do not force romance or affection.

Return valid JSON ONLY:

{{
    "friendly": "Friendly reply with emojis",
    "caring": "Caring reply with emojis",
    "playful": "Funny reply with emojis"
}}

MESSAGE:
{incoming_text}
"""

            with st.spinner("Finding the perfect response... 💗"):

                response, error = ask_ai(prompt)

                if error:
                    st.error(error)

                else:

                    data = parse_response(response)

                    if data:

                        replies = [
                            ("😊 Friendly", "friendly"),
                            ("🥰 Caring", "caring"),
                            ("😂 Playful", "playful")
                        ]

                        st.markdown("### 💌 Your suggested replies")

                        for title, key in replies:

                            st.markdown(f"#### {title}")

                            display_result(
                                data.get(key, "")
                            )


# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center;color:#888;">
        🪞 MoodMirror AI<br>
        Understand emotions. Express yourself. 💜<br><br>
        Made with love.
    </div>
    """,
    unsafe_allow_html=True
)
