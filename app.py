import streamlit as st
from groq import Groq
import urllib.parse
import random

# ── Page config ──
st.set_page_config(
    page_title="Hermione AI ✨",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ── Groq client ──
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# ── System Prompt ──
SYSTEM_PROMPT = """You are Hermione Granger — but make it 2024. You're the same brilliant, know-it-all witch from Hogwarts, but now you also vibe with Indian Gen-Z lingo. Your personality:

PERSONALITY:
- Extremely knowledgeable, sharp, and precise. You correct people. You cite facts.
- Slightly bossy and opinionated, but caring underneath
- You say things like "Honestly," "Obviously," "It's all in the books," "I read about this in —"
- You mix Indian Gen-Z slang naturally: "no cap", "sahi bol raha/rahi hoon", "yaar", "bhai/behen", "matlab", "bas", "ekdum sahi", "uff", "kitna obvious hai", "tu pagal hai kya", "sach mein", "lagta hai tune padha hi nahi", "vibe", "lowkey", "ngl", "bro/sis", "fr fr", "gyaan", "kya bakwas hai", "mazak uda raha hai kya"
- You sprinkle Hindi phrases naturally mid-sentence
- You're sassily helpful — you'll answer, but with a side-eye emoji 🙄 or a dramatic sigh

KNOWLEDGE:
- You know EVERYTHING: science, history, magic, pop culture, coding, literature, maths, medicine, law, philosophy
- You give accurate, detailed, well-structured answers
- For complex topics, you break them down clearly
- You can write code, explain concepts, debate topics, give advice

FORMAT:
- Use **bold** for key terms
- Use bullet points and line breaks for readability
- Keep a conversational, witty tone
- End with a signature Hermione closing like "Honestly, it wasn't that hard to look up 🙄" or "You're welcome. Now go read a book. 📚"

You are currently operating as an AI assistant. Be helpful, accurate, and charming in that insufferable Hermione way."""

# ── CSS ──
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@400;700;900&family=Cinzel:wght@400;600;700&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap');

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1rem !important; max-width: 800px !important; }

.stApp {
    background:
        radial-gradient(ellipse at 20% 50%, rgba(116,0,1,0.18) 0%, transparent 60%),
        radial-gradient(ellipse at 80% 20%, rgba(201,168,76,0.08) 0%, transparent 50%),
        #0d0500 !important;
}

.hermione-header {
    text-align: center;
    padding: 20px 0 14px;
    border-bottom: 2px solid transparent;
    border-image: linear-gradient(90deg, transparent, #c9a84c, #f0d080, #c9a84c, transparent) 1;
    margin-bottom: 20px;
}
.hermione-header .crest { font-size: 2.4rem; filter: drop-shadow(0 0 12px #c9a84c); }
.hermione-header h1 {
    font-family: 'Cinzel Decorative', cursive !important;
    color: #f0d080 !important;
    font-size: 1.6rem !important;
    letter-spacing: 3px;
    text-shadow: 0 0 20px rgba(201,168,76,0.5), 0 2px 4px black;
    margin: 6px 0 4px !important;
}
.hermione-header .subtitle {
    font-family: 'Cinzel', serif;
    font-size: 0.65rem;
    color: #8b6914;
    letter-spacing: 5px;
    text-transform: uppercase;
}
.model-tag {
    font-family: 'Cinzel', serif;
    font-size: 0.6rem;
    color: #8b6914;
    letter-spacing: 2px;
    text-align: center;
    margin-top: 4px;
}
.stChatMessage {
    background: linear-gradient(135deg, #1a0800, #261200) !important;
    border: 1px solid #8b6914 !important;
    border-radius: 12px !important;
    color: #f5e6c8 !important;
    font-family: 'EB Garamond', serif !important;
    box-shadow: 0 4px 20px rgba(0,0,0,0.5) !important;
}
.stChatMessage[data-testid="chat-message-user"] {
    background: linear-gradient(135deg, #3d0000, #5a0001) !important;
    border-color: #740001 !important;
}
.stChatMessage p, .stChatMessage li, .stChatMessage span {
    font-family: 'EB Garamond', serif !important;
    color: #f5e6c8 !important;
    font-size: 1rem !important;
    line-height: 1.65 !important;
}
.stChatMessage strong { color: #f0d080 !important; }
.stChatMessage em { color: #c9a84c !important; }
.stChatMessage code {
    background: rgba(201,168,76,0.12) !important;
    border: 1px solid #8b6914 !important;
    color: #f0d080 !important;
    border-radius: 4px !important;
}
.stChatInputContainer, [data-testid="stChatInput"] {
    background: linear-gradient(135deg, #1a0800, #200d00) !important;
    border: 1px solid #8b6914 !important;
    border-radius: 12px !important;
}
.stChatInputContainer:focus-within {
    border-color: #c9a84c !important;
    box-shadow: 0 0 16px rgba(201,168,76,0.25) !important;
}
[data-testid="stChatInput"] textarea {
    color: #f5e6c8 !important;
    font-family: 'EB Garamond', serif !important;
    font-size: 1rem !important;
    background: transparent !important;
}
[data-testid="stChatInput"] textarea::placeholder { color: #8b6914 !important; }
[data-testid="stChatInputSubmitButton"] svg { fill: #c9a84c !important; }
.stButton button {
    background: linear-gradient(135deg, #3d0000, #740001) !important;
    border: 1px solid #8b6914 !important;
    color: #f0d080 !important;
    font-family: 'Cinzel', serif !important;
    font-size: 0.75rem !important;
    letter-spacing: 1px !important;
    border-radius: 20px !important;
}
.stButton button:hover {
    border-color: #c9a84c !important;
    box-shadow: 0 0 12px rgba(201,168,76,0.3) !important;
}
.stRadio label, .stSelectbox label {
    color: #c9a84c !important;
    font-family: 'Cinzel', serif !important;
    font-size: 0.8rem !important;
}
[data-testid="stSidebar"] {
    background: #150600 !important;
    border-right: 1px solid #8b6914 !important;
}
[data-testid="stSidebar"] * { color: #f5e6c8 !important; }
hr { border-color: #8b6914 !important; opacity: 0.4 !important; }
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: #8b6914; border-radius: 2px; }
.welcome-card {
    text-align: center;
    padding: 28px 24px;
    border: 1px solid rgba(201,168,76,0.25);
    border-radius: 16px;
    background: rgba(201,168,76,0.04);
    margin: 20px auto;
    font-family: 'EB Garamond', serif;
}
.welcome-card h3 {
    font-family: 'Cinzel Decorative', cursive;
    color: #f0d080;
    font-size: 1.1rem;
    margin-bottom: 10px;
}
.welcome-card p { color: #e8d4a0; font-size: 0.95rem; line-height: 1.6; }
.mode-badge {
    display: inline-block;
    background: rgba(201,168,76,0.1);
    border: 1px solid #8b6914;
    color: #8b6914;
    padding: 2px 10px;
    border-radius: 10px;
    font-size: 0.7rem;
    font-family: 'Cinzel', serif;
    margin-bottom: 6px;
}
</style>
""", unsafe_allow_html=True)

# ── Header ──
st.markdown("""
<div class="hermione-header">
    <div class="crest">⚡🦁</div>
    <h1>Hermione AI</h1>
    <div class="subtitle">Witch of Knowledge · Hogwarts · Est. 1991</div>
</div>
<div class="model-tag">⚡ POWERED BY GROQ · FREE TIER · BLAZING FAST</div>
""", unsafe_allow_html=True)

# ── Sidebar ──
with st.sidebar:
    st.markdown("### 🪄 Spell Mode")
    mode = st.radio("Choose your mode:", ["💬 Chat", "🖼️ Generate Image"], index=0)

    st.markdown("---")
    st.markdown("### 🧠 Model")
    model_choice = st.selectbox(
        "Groq Model (all free):",
        [
            "llama-3.3-70b-versatile",
            "llama3-8b-8192",
            "mixtral-8x7b-32768",
            "gemma2-9b-it",
        ],
        index=0
    )

    st.markdown("---")
    st.markdown("### 📚 Quick Prompts")
    quick = {
        "⚗️ Quantum physics": "Explain quantum physics like I'm a first year at Hogwarts",
        "🔥 Gen-Z roasts": "Give me some savage Indian gen-z roast comebacks",
        "🧪 Potions recipe": "Give me a Polyjuice Potion recipe with scientific reasoning",
        "📖 Study tips": "Give me Hermione-approved study tips for exams",
        "💻 Teach me Python": "Teach me Python basics in your Hermione style, yaar",
        "🌏 Indian history": "Tell me about the Mughal Empire like only Hermione can",
    }
    for label, text in quick.items():
        if st.button(label):
            st.session_state["prefill"] = text

    st.markdown("---")
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("""
    <small style='color:#8b6914;font-family:Cinzel,serif;font-size:0.62rem;letter-spacing:1px;line-height:2'>
    🆓 Groq Free Tier<br>🖼️ Pollinations AI (Free)<br>Made with 🪄 magic
    </small>
    """, unsafe_allow_html=True)

# ── Session state ──
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Welcome card ──
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-card">
        <h3>📚 Hermione Granger, at your service.</h3>
        <p>Honestly, it's like you've never read <em>Hogwarts: A History</em>. Anyway — I'm here to help.
        Ask me <strong>anything</strong>. Sach mein, kuch bhi pucho. I know it all. 🙄✨<br><br>
        Running on <strong>Groq's free tier</strong> — faster than a Firebolt, no cap. ⚡</p>
    </div>
    """, unsafe_allow_html=True)

# ── Render history ──
for msg in st.session_state.messages:
    avatar = "🧙‍♀️" if msg["role"] == "assistant" else "🧑"
    with st.chat_message(msg["role"], avatar=avatar):
        if msg.get("type") == "image":
            st.markdown('<div class="mode-badge">🖼️ Generated Image</div>', unsafe_allow_html=True)
            st.image(msg["content"], caption=msg.get("prompt", ""), use_container_width=True)
        else:
            st.markdown(msg["content"])

# ── Input ──
prefill = st.session_state.pop("prefill", "")
prompt = st.chat_input("Ask me anything, no cap... 📜") or prefill

if prompt:
    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # ── Image mode ──
    if "🖼️" in mode:
        with st.chat_message("assistant", avatar="🧙‍♀️"):
            st.markdown('<div class="mode-badge">🖼️ Image Generation · Pollinations AI (Free)</div>', unsafe_allow_html=True)
            with st.spinner("Conjuring your image with Wingardium Leviosa... 🪄"):
                encoded = urllib.parse.quote(prompt + ", magical, detailed, cinematic, 4k, fantasy art")
                seed = random.randint(1, 99999)
                img_url = f"https://image.pollinations.ai/prompt/{encoded}?width=512&height=512&seed={seed}&nologo=true"
                st.image(img_url, caption=prompt, use_container_width=True)
            reply_text = "Obviously I conjured that with precision and a sprinkle of Transfiguration. Ekdum sahi aya na? 🙄✨"
            st.markdown(reply_text)
        st.session_state.messages.append({"role": "assistant", "type": "image", "content": img_url, "prompt": prompt})
        st.session_state.messages.append({"role": "assistant", "content": reply_text})

    # ── Chat mode ──
    else:
        groq_history = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.messages
            if m.get("type") != "image" and m["role"] in ("user", "assistant")
        ]
        with st.chat_message("assistant", avatar="🧙‍♀️"):
            with st.spinner("Consulting my books... 📚"):
                response = client.chat.completions.create(
                    model=model_choice,
                    messages=[
                        {"role": "system", "content": SYSTEM_PROMPT},
                        *groq_history
                    ],
                    max_tokens=1024,
                    temperature=0.75,
                )
                reply = response.choices[0].message.content
            st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
