import streamlit as st
from pypdf import PdfReader

st.set_page_config(
    page_title="The Bureaucracy Slayer",
    page_icon="⚔️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    div[data-testid="stSidebar"] {
        background-color: #1E1E2E;
        color: #CDD6F4;
    }
    div.stButton > button:first-child {
        background-color: #F38BA8;
        color: #11111B;
        font-weight: bold;
        border: None;
        border-radius: 8px;
        transition: transform 0.2s ease, background-color 0.2s ease;
    }
    div.stButton > button:first-child:hover {
        background-color: #F8B4C4;
        color: #11111B;
        transform: translateY(-2px);
    }
    h1 {
        color: #F38BA8;
        font-family: 'Inter', sans-serif;
    }
    .stAlert {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

st.title("The Bureaucracy Slayer ⚔️")
st.markdown("Upload long, scary PDFs (contracts, ToS, notices) and get a blunt, actionable summary. Start slaying bureaucracy now.")

st.sidebar.title("Settings")
api_key = st.sidebar.text_input("Gemini API Key", type="password")
st.sidebar.markdown(
    "Get your [free Gemini API key here](https://aistudio.google.com/app/apikey) to power this tool."
)
st.sidebar.markdown("---")
st.sidebar.info(
    "Your key is only used for the current session and never stored permanently."
)

uploaded_file = st.file_uploader("Upload your document (PDF)", type=["pdf"])

if st.button("Slay the Paperwork ⚔️", type="primary", use_container_width=True):
    if not api_key:
        st.error("Please provide a Gemini API Key in the sidebar.")
    elif not uploaded_file:
        st.warning("Please upload a PDF document before clicking.")
    else:
        with st.spinner("Slaying the bureaucracy... (This might take a minute ⏳)"):
            try:
                # 1. Parse PDF using pypdf
                reader = PdfReader(uploaded_file)
                text = ""
                for page in reader.pages:
                    extracted = page.extract_text()
                    if extracted:
                        text += extracted + "\n"
                
                if not text.strip():
                    st.error("Could not extract any text from the PDF. It might be a scanned image or protected.")
                else:
                    # 2. Call Gemini API using the new google-genai SDK
                    from google import genai
                    from google.genai import types

                    client = genai.Client(api_key=api_key)
                    
                    system_prompt = (
                        "You are a cynical, protective legal auditor. Your goal is to review the provided document "
                        "and protect the user from 'traps' like auto-renewals, hidden fees, complex jargon, or strict deadlines. "
                        "Be blunt, direct, and use plain English (no legalese!).\n\n"
                        "Provide your output strictly in three sections, without adding intro/outro filler text:\n\n"
                        "### 1. Action Plan\n"
                        "Provide a Markdown Table with exactly these columns: [Task, Hard Deadline, Consequence of Missing, Priority].\n\n"
                        "### 2. Sneaky Clauses\n"
                        "Written in plain English. Point out the absolute worst parts of the document (traps, hidden fees, weird clauses, non-competes, etc.). "
                        "If it's clean, say so, but stay suspicious.\n\n"
                        "### 3. First Step\n"
                        "A single, clear call to action. What is the absolute FIRST thing the user should do right now?"
                    )
                    
                    # Some accounts/regions don't support certain models, so we try a few fallbacks
                    models_to_try = ["gemini-2.5-flash", "gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-pro", "gemini-pro"]
                    response = None
                    last_error = None
                    
                    for model_name in models_to_try:
                        try:
                            response = client.models.generate_content(
                                model=model_name,
                                contents=text,
                                config=types.GenerateContentConfig(
                                    system_instruction=system_prompt,
                                )
                            )
                            # If successful, break out of loop
                            break
                        except Exception as e:
                            last_error = e
                            continue
                    
                    if not response:
                        raise Exception(f"Failed to generate with any model. Last error: {str(last_error)}")
                    
                    st.success("Document Slayed! 🎉")
                    st.markdown(response.text)
                    
            except Exception as e:
                # Add a helpful hint for common API key errors
                error_msg = str(e)
                if "API_KEY_INVALID" in error_msg or "400" in error_msg or "version not found" in error_msg.lower() or "not found" in error_msg.lower():
                    st.error(f"API Error: Please double-check your Gemini API key. Ensure it was copied completely without extra spaces. Details: {error_msg}")
                else:
                    st.error(f"An error occurred: {error_msg}")

st.markdown("---")
st.caption(
    "⚠️ **Disclaimer:** This tool is AI-powered and is not a replacement for professional legal or financial advice. "
    "Use it to understand documents faster, but always consult a lawyer for serious matters."
)
