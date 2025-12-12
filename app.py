
import hashlib
import streamlit as st
import requests
import os
from dotenv import load_dotenv
load_dotenv()

import hashlib
# --- Session state initialization (must be after Streamlit starts) ---
if 'users' not in st.session_state:
    st.session_state['users'] = {}
    # Add default admin user
    st.session_state['users']['admin'] = hashlib.sha256('admin@123'.encode()).hexdigest()
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
if 'custom_models' not in st.session_state:
    st.session_state['custom_models'] = {}

# --- Authentication logic ---
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    users = st.session_state['users']
    if username in users:
        return False, "Username already exists."
    users[username] = hash_password(password)
    return True, "Registration successful! Please log in."

def login_user(username, password):
    users = st.session_state['users']
    if username in users and users[username] == hash_password(password):
        st.session_state['logged_in'] = True
        st.session_state['username'] = username
        return True, "Login successful!"
    return False, "Invalid username or password."

# --- Login/Registration UI ---
if not st.session_state['logged_in']:
    st.markdown('<div class="main-header" style="text-align:center;">🏛️ LLM Council</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header" style="text-align:center;">Multiple AI models deliberate together to answer your toughest questions</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center;'>Login or Register</h2>", unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["Login", "Register"])
    with tab1:
        login_username = st.text_input("Username", key="login_username")
        login_password = st.text_input("Password", type="password", key="login_password")
        if st.button("Login"):
            ok, msg = login_user(login_username, login_password)
            if ok:
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)
    with tab2:
        reg_username = st.text_input("Username", key="reg_username")
        reg_password = st.text_input("Password", type="password", key="reg_password")
        if st.button("Register"):
            ok, msg = register_user(reg_username, reg_password)
            if ok:
                st.success(msg)
            else:
                st.error(msg)
    st.stop()

# --- Custom Model Addition ---
st.sidebar.header("Add Custom Model")
if 'custom_models' not in st.session_state:
    st.session_state['custom_models'] = {}
custom_name = st.sidebar.text_input("Model Name (display)")
custom_id = st.sidebar.text_input("Model ID (API)")
custom_key = st.sidebar.text_input("API Key (optional)", type="password")
if st.sidebar.button("Add Model"):
    if custom_name and custom_id:
        st.session_state['custom_models'][custom_id] = {
            'name': custom_name,
            'api_key': custom_key
        }
        st.success(f"Added custom model: {custom_name}")
    else:
        st.error("Please provide both a name and model ID.")


# ...existing code...


# ...existing code...

# VERIFIED WORKING free models (December 2024)
MODEL_DISPLAY_NAMES = {
    # Accessible models with your API keys
    "mistralai/mistral-7b-instruct": "Mistral 7B Instruct (Hugging Face)",
    "openai/gpt-3.5-turbo": "OpenAI GPT-3.5 Turbo",
    "gemini-1.5-pro": "Google Gemini 1.5 Pro",
}

# --- Merge custom models into council options (must be after MODEL_DISPLAY_NAMES is defined) ---
MODEL_DISPLAY_NAMES.update({k: v['name'] for k, v in st.session_state['custom_models'].items()})
MODEL_OPTIONS = list(MODEL_DISPLAY_NAMES.keys())

from vertexai.generative_models import GenerativeModel
import os
# Set up Google credentials for Vertex AI
GEMINI_SERVICE_ACCOUNT = "llm-council-481015-ae49fd40f4db.json"
if os.path.exists(GEMINI_SERVICE_ACCOUNT):
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GEMINI_SERVICE_ACCOUNT

def call_gemini_vertex_ai(prompt, project="llm-council-481015", location="us-central1", model="gemini-1.5-pro"):
    try:
        gemini_model = GenerativeModel(model)
        response = gemini_model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"❌ Gemini Vertex AI Error: {e}"

import streamlit as st
import requests
import os
from dotenv import load_dotenv
load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"

# VERIFIED WORKING free models (December 2024)
MODEL_DISPLAY_NAMES = {
    # Accessible models with your API keys
    "mistralai/mistral-7b-instruct": "Mistral 7B Instruct (Hugging Face)",
    "openai/gpt-3.5-turbo": "OpenAI GPT-3.5 Turbo",
    "gemini-1.5-pro": "Google Gemini 1.5 Pro",
}

MODEL_OPTIONS = list(MODEL_DISPLAY_NAMES.keys())

DEFAULT_COUNCIL_MODELS = [
    "mistralai/mistral-7b-instruct",
    "openai/gpt-3.5-turbo",
]

DEFAULT_CHAIRMAN_MODEL = "openai/gpt-3.5-turbo"


st.set_page_config(page_title="LLM Council", page_icon="🏛️", layout="wide")

# --- Session state initialization (must be after Streamlit starts) ---
if 'users' not in st.session_state:
    st.session_state['users'] = {}
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
if 'custom_models' not in st.session_state:
    st.session_state['custom_models'] = {}

# --- Custom CSS for professional look ---
st.markdown('''
<style>
body, .stApp {
    background: #181c24 !important;
    color: #e0e6ed !important;
}
.main-header {
    font-size: 2.5rem;
    font-weight: bold;
    color: #fff;
    margin-bottom: 0.5rem;
    letter-spacing: 1px;
}
.sub-header {
    font-size: 1.2rem;
    color: #b3b8c5;
    margin-bottom: 2rem;
}
.stSidebarContent {
    background: #20232a !important;
}
.stMultiSelect, .stSelectbox {
    background: #232733 !important;
    border-radius: 10px !important;
    color: #fff !important;
    font-size: 1.05rem !important;
    border: none !important;
    min-width: 260px !important;
    max-width: 350px !important;
}
.stMultiSelect .css-12jo7m5, .stMultiSelect .css-1r6slb0 {
    background: #e74c3c !important;
    color: #fff !important;
    border-radius: 6px !important;
    font-weight: 600;
    padding: 0.2rem 0.8rem !important;
    margin: 0.1rem 0.2rem 0.1rem 0 !important;
    border: none !important;
    box-shadow: none !important;
    max-width: 95vw !important;
    white-space: normal !important;
    overflow: visible !important;
}
.stMultiSelect .css-12jo7m5 svg, .stMultiSelect .css-1r6slb0 svg {
    color: #fff !important;
}
.stSelectbox>div>div>div>div {
    color: #fff !important;
}
.stButton>button {
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600;
    padding: 0.5rem 1.5rem;
    margin-top: 0.5rem;
}
.council-response {
    background: #232733;
    border-left: 5px solid #667eea;
    padding: 1rem;
    border-radius: 0.5rem;
    margin-bottom: 1rem;
    color: #e0e6ed;
    font-size: 1.05rem;
}
.error-response {
    background: #4b3f2c;
    color: #ffe6b3;
    border-left: 5px solid #eab308;
    padding: 1rem;
    border-radius: 0.5rem;
    margin-bottom: 1rem;
    font-size: 1.05rem;
}
.chairman-box {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    padding: 2rem;
    border-radius: 1rem;
    margin: 1.5rem 0;
    box-shadow: 0 4px 16px rgba(0,0,0,0.15);
    font-size: 1.15rem;
    font-weight: 500;
}
.stTextArea textarea {
    background: #232733 !important;
    color: #fff !important;
    border-radius: 8px !important;
    font-size: 1.1rem;
}
.stMarkdown h2, .stMarkdown h3 {
    color: #fff !important;
}
.success-box {
    background: #1e4d2b;
    border-left: 4px solid #48bb78;
    padding: 0.8rem;
    border-radius: 0.5rem;
    margin: 0.5rem 0;
    color: #c6f6d5;
}
.warning-box {
    background: #744210;
    border-left: 4px solid #ed8936;
    padding: 0.8rem;
    border-radius: 0.5rem;
    margin: 0.5rem 0;
    color: #feebc8;
}
.info-box {
    background: #1e3a5f;
    border-left: 4px solid #4299e1;
    padding: 0.8rem;
    border-radius: 0.5rem;
    margin: 0.5rem 0;
    color: #bee3f8;
    font-size: 0.9rem;
}
</style>
''', unsafe_allow_html=True)

st.markdown('<div class="main-header">🏛️ LLM Council</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Multiple AI models deliberate together to answer your toughest questions</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("Configuration")

    st.markdown("---")

    council_models_display = st.multiselect(
        "Council Members",
        options=[MODEL_DISPLAY_NAMES[m] for m in MODEL_OPTIONS],
        default=[MODEL_DISPLAY_NAMES[m] for m in DEFAULT_COUNCIL_MODELS]
    )
    council_models = [k for k, v in MODEL_DISPLAY_NAMES.items() if v in council_models_display]

    chairman_model_display = st.selectbox(
        "Chairman Model",
        options=[MODEL_DISPLAY_NAMES[m] for m in MODEL_OPTIONS],
        index=MODEL_OPTIONS.index(DEFAULT_CHAIRMAN_MODEL)
    )
    chairman_model = [k for k, v in MODEL_DISPLAY_NAMES.items() if v == chairman_model_display][0]

    st.markdown("---")
    st.markdown('<div class="info-box">💡 <b>Free Tier & Model Info:</b><br>'
        '• OpenAI and Google models require valid API keys and may have usage/billing limits.<br>'
        '• Mistral 7B Instruct (Hugging Face) is free with a Hugging Face API key (rate limits apply).<br>'
        '• Most public/free endpoints are discontinued or rate-limited.<br>'
        '• For best results, use your own API keys and monitor provider dashboards for quota.<br>'
        '• Default chairman: OpenAI GPT-3.5 Turbo (ChatGPT).'
        '</div>', unsafe_allow_html=True)

def call_model_via_openrouter(model, prompt):
    """Call any model through OpenRouter API"""
    # Use Vertex AI for Gemini
    if model == "gemini-1.5-pro":
        return call_gemini_vertex_ai(prompt)

    # Otherwise, use OpenRouter
    if not OPENROUTER_API_KEY:
        return "Error: OPENROUTER_API_KEY not set. Please add it to your .env file and restart the app."

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:8501",
        "X-Title": "LLM Council App"
    }

    data = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "max_tokens": 1000,
        "temperature": 0.7
    }

    try:
        r = requests.post(OPENROUTER_API_URL, headers=headers, json=data, timeout=90)
        r.raise_for_status()
        response_json = r.json()

        if "choices" in response_json and len(response_json["choices"]) > 0:
            return response_json["choices"][0]["message"]["content"]
        else:
            return f"Error: Unexpected response format: {response_json}"

    except requests.exceptions.HTTPError as e:
        error_msg = ""
        try:
            error_detail = r.json()
            error_msg = error_detail.get("error", {}).get("message", str(e))
        except:
            error_msg = str(e)

        if r.status_code == 429:
            return "⏳ Rate limit reached. Free tier: 50 req/day. Add $10 credits for 1000/day or wait until tomorrow."
        elif r.status_code == 402:
            return f"💳 Payment required: This model needs credits. Try a free model or add credits."
        elif r.status_code == 401:
            return f"🔐 Invalid API key. Check your .env file."
        elif r.status_code == 404:
            return f"❌ Model unavailable: '{model}' - This free model may have been discontinued. Try 'mistralai/mistral-7b-instruct:free' instead."
        else:
            return f"❌ HTTP {r.status_code}: {error_msg}"
    except requests.exceptions.Timeout:
        return "⏱️ Timeout: Model took too long. Try again."
    except Exception as e:
        return f"❌ Error: {str(e)}"

question = st.text_area("Ask your question to the LLM Council:", height=100, placeholder="e.g., What is LLaMA and why is it important?")

if st.button("🚀 Submit to Council") and question and len(council_models) >= 1:
    if not OPENROUTER_API_KEY:
        st.error("❌ Cannot proceed: OPENROUTER_API_KEY not found.")
        st.info("Please create a `.env` file with your OpenRouter API key and restart.")
    else:
        import time

        st.markdown('<h3>📊 Stage 1: Council Responses</h3>', unsafe_allow_html=True)
        council_answers = {}

        for idx, model in enumerate(council_models):
            display_name = MODEL_DISPLAY_NAMES.get(model, model)
            is_free = ":free" in model
            emoji = "🆓" if is_free else "💰"

            with st.spinner(f"⏳ {display_name} is thinking..."):
                answer = call_model_via_openrouter(model, question)
                council_answers[display_name] = answer

                # Check if response is an error
                is_error = any(marker in answer for marker in ["Error", "❌", "⏳", "💳", "🔐", "⏱️"])

                if is_error:
                    st.markdown(f'<div class="error-response"><b>{display_name}</b> {emoji}<br>{answer}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="council-response"><b>{display_name}</b> {emoji}<br>{answer}</div>', unsafe_allow_html=True)

            # Add delay between requests (except after last)
            if idx < len(council_models) - 1:
                time.sleep(2)

        # Only synthesize if we have valid responses
        valid_responses = {k: v for k, v in council_answers.items()
                          if not any(marker in v for marker in ["Error", "❌", "⏳", "💳", "🔐", "⏱️"])}

        if valid_responses:
            st.markdown('<h3>🎯 Stage 2: Chairman Synthesis</h3>', unsafe_allow_html=True)
            chairman_prompt = (
                f"You are the chairman synthesizing responses from multiple AI models.\n\n"
                f"Original question: {question}\n\n"
                f"Council members' responses:\n" +
                "\n\n".join([f"**{m}**: {a}" for m, a in valid_responses.items()]) +
                "\n\nPlease provide a comprehensive, well-reasoned final answer that:\n"
                "1. Synthesizes the best insights from all council members\n"
                "2. Resolves any contradictions or differences in perspective\n"
                "3. Provides a balanced, thorough conclusion\n"
                "4. Highlights key areas of agreement and any notable disagreements\n"
                "5. Offers additional context or nuance where appropriate"
            )

            chairman_display = MODEL_DISPLAY_NAMES.get(chairman_model, chairman_model)
            with st.spinner(f"⏳ {chairman_display} (Chairman) is synthesizing..."):
                final = call_model_via_openrouter(chairman_model, chairman_prompt)

                is_error = any(marker in final for marker in ["Error", "❌", "⏳", "💳", "🔐", "⏱️"])

                if is_error:
                    st.markdown(f'<div class="error-response"><b>Chairman Error:</b><br>{final}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="chairman-box"><b>📋 Chairman\'s Final Answer</b><br><br>{final}</div>', unsafe_allow_html=True)
        else:
            st.error("❌ No valid responses received from any council members.")
            st.info("💡 **Troubleshooting:**\n- Check if you've hit the 50 req/day free tier limit\n- Try using only 'Mistral 7B Instruct (Free)'\n- Or add $5-10 credits to your OpenRouter account")

st.markdown("---")
st.markdown('<div style="text-align:center; color:#b3b8c5; font-size:1.05rem; margin-top:2rem;">'
            'Crafted with ❤️ using Streamlit<br>'
            'Developed by <b>Vedang</b>'
            '</div>', unsafe_allow_html=True)
