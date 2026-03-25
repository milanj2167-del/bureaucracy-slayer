# The Bureaucracy Slayer ⚔️

**The Bureaucracy Slayer** is a high-impact, AI-powered Streamlit web application designed to help users (students, freelancers, small business owners) stop feeling overwhelmed by long, complex PDFs like contracts, government notices, or terms of service. 

By leveraging the extremely fast **Google Gemini 1.5/2.5 Flash** models, the app acts as a cynical, protective legal auditor. It digests the scary paperwork and spits out a clear, blunt action plan—protecting users from hidden fees, auto-renewals, and weird deadlines.

![The Bureaucracy Slayer](https://img.shields.io/badge/Status-Active-success) ![Python](https://img.shields.io/badge/Python-3.9+-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-1.40+-FF4B4B) ![Gemini](https://img.shields.io/badge/AI-Google_Gemini-orange)

## Features 🚀

- **Instant PDF Parsing:** Uses `pypdf` to securely extract text locally from any uploaded document.
- **The AI Legal Auditor:** Employs a custom system prompt that commands the Gemini model to act as a cynical protector. No legalese—just plain English.
- **Action Plan Generation:** Automatically builds a priority table of tasks, hard deadlines, and the consequences of missing them.
- **Sneaky Clause Detection:** A dedicated section that explicitly calls out "traps" like non-competes or hidden fees.
- **First Step CTA:** Tells you the absolute immediate first thing you need to do.
- **Privacy-First:** You supply your own Google Gemini API key; it is only used for the session and never stored.

## How to Run Locally 💻

You don't need a separate backend! Streamlit handles both the UI and the Python execution in one go.

### 1. Clone the repository
```bash
git clone https://github.com/your-username/bureaucracy-slayer.git
cd bureaucracy-slayer
```

### 2. Set up a Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the App
```bash
streamlit run app.py
```

### 5. Get your Free API Key
- Go to [Google AI Studio](https://aistudio.google.com/app/apikey) and generate a free Gemini API key.
- Paste it into the app sidebar when running!

## Tech Stack 🛠️

- **Frontend/Backend:** [Streamlit](https://streamlit.io/)
- **AI Model:** [Google GenAI SDK](https://github.com/googleapis/python-genai) (Gemini 2.5/1.5 Flash Support)
- **PDF Extraction:** `pypdf`

## Disclaimer ⚠️

This tool is AI-powered and is meant for educational and organizational purposes. **It is not a replacement for a human lawyer or professional financial advice.** Use it to understand documents faster, but always consult a professional for serious legal matters.
