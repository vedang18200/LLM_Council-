# LLM Council

A professional, multi-LLM council app built with Streamlit. Multiple AI models deliberate together to answer your toughest questions.

## Features
- Login and registration system (default: admin / admin@123)
- Add your own custom LLM models (API key support)
- Council and chairman model selection (default chairman: OpenAI GPT-3.5 Turbo)
- Supports OpenAI, Hugging Face, and Google Gemini (with API keys)
- Modern, professional UI

## Setup
1. **Clone the repo:**
   ```
   git clone https://github.com/vedang18200/LLM_Council-.git
   cd LLM_Council
   ```
2. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```
3. **Configure environment variables:**
   - Copy `.env.example` to `.env` and fill in your API keys:
     - `OPENAI_API_KEY`, `GOOGLE_API_KEY`, `HF_API_TOKEN`, `OPENROUTER_API_KEY`
   - For Google Gemini, place your service account JSON in the project root and set the filename in the code if needed.
4. **Run the app:**
   ```
   streamlit run app.py
   ```

## Deployment
- Deploy on [Streamlit Community Cloud](https://streamlit.io/cloud) or your own server.
- Make sure to add `.env` and any service account JSON to `.gitignore` (already set).

## Security
- Never commit your `.env` or service account JSON to public repositories.

## Credits
Crafted with ❤️ using Streamlit. Developed by Vedang.
