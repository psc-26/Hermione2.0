# ⚡ Hermione AI — Streamlit Deployment Guide

## 📁 Files
```
hermione_streamlit/
├── app.py
├── requirements.txt
└── .streamlit/
    └── secrets.toml
```

## 🆓 APIs Used (All Free!)
| Feature | Provider |
|---|---|
| 🧠 AI Chat | Groq (Llama 3.3 70B) |
| 🖼️ Image Generation | Pollinations AI |
| 🚀 Hosting | Streamlit Cloud |

---

## 🚀 Deploy on Streamlit Cloud (Free)

### Step 1 — Get your FREE Groq API Key
1. Go to https://console.groq.com
2. Sign up → **API Keys** → **Create API Key**
3. Copy your key (starts with `gsk_...`)

### Step 2 — Push to GitHub
1. Create a new GitHub repo (e.g. `hermione-ai`)
2. Upload these files maintaining the structure:
   - `app.py`
   - `requirements.txt`
   - `.streamlit/secrets.toml`  ← replace with your real key first!

### Step 3 — Deploy on Streamlit Cloud
1. Go to https://share.streamlit.io
2. Sign in with GitHub
3. Click **New app**
4. Select your repo → branch `main` → file `app.py`
5. Click **Advanced settings** → **Secrets**
6. Paste this:
   ```
   GROQ_API_KEY = "gsk_xxxxxxxxxxxxxxxxxx"
   ```
7. Click **Deploy** 🎉

### Step 4 — Done!
You'll get a free public URL like:
`https://your-app-name.streamlit.app`

---

## 🏃 Run Locally (optional)
```bash
pip install -r requirements.txt
streamlit run app.py
```
Make sure `.streamlit/secrets.toml` has your real Groq API key.

---

## ✨ Features
- 🧙‍♀️ Hermione Granger personality with Indian Gen-Z lingo
- ⚡ Blazing fast responses via Groq
- 🖼️ Free image generation via Pollinations AI
- 🎨 Full Hogwarts-themed UI
- 🧠 Switch between Llama, Mixtral, Gemma models
- 📚 Quick prompt shortcuts in sidebar
