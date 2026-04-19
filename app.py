import streamlit as st
import google.generativeai as genai

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="AI Study Notes",
    page_icon="📚",
    layout="centered"
)

# ─────────────────────────────────────────────
# SIMPLE CLEAN CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>

/* Base */
body, .stApp {
    background-color: #0f172a;
    color: #e2e8f0;
    font-family: Arial, sans-serif;
}

/* Container */
.block-container {
    max-width: 700px;
    padding: 2rem;
}

/* Header */
h1 {
    text-align: center;
    color: #38bdf8;
}

/* Inputs */
input, textarea {
    background: #1e293b !important;
    color: white !important;
    border-radius: 8px !important;
    border: 1px solid #334155 !important;
    padding: 10px !important;
}

/* Button */
.stButton > button {
    width: 100%;
    background: #38bdf8;
    color: black;
    border-radius: 8px;
    padding: 10px;
    font-weight: bold;
    border: none;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #0ea5e9;
}

/* Output box */
.notes-card {
    background: #1e293b;
    padding: 15px;
    border-radius: 10px;
    margin-top: 15px;
}

</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
st.title("📚 AI Study Notes")
st.caption("Generate structured notes instantly")

# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "api_key" not in st.session_state:
    st.session_state.api_key = ""

# ─────────────────────────────────────────────
# INPUTS
# ─────────────────────────────────────────────
api_key = st.text_input(
    "🔑 Gemini API Key",
    type="password",
    value=st.session_state.api_key,
    placeholder="AIza..."
)
st.session_state.api_key = api_key

topic = st.text_input(
    "📌 Topic",
    placeholder="e.g. Photosynthesis, Recursion..."
)

detail = st.selectbox(
    "🧠 Detail Level",
    ["Brief (quick revision)", "Standard (balanced)", "In-depth (exam prep)"]
)

generate = st.button("✨ Generate Notes")

# ─────────────────────────────────────────────
# PROMPT BUILDER
# ─────────────────────────────────────────────
DETAIL_MAP = {
    "Brief (quick revision)": "concise bullet points, 3-5 key points only",
    "Standard (balanced)": "clear explanation with key points, examples, and a short summary",
    "In-depth (exam prep)": "thorough coverage with explanation, key concepts, examples, common misconceptions, important questions, and a detailed summary",
}

def build_prompt(topic: str, detail: str) -> str:
    instruction = DETAIL_MAP[detail]
    return f"""
You are an expert tutor. Create well-structured study notes on: "{topic}"
Format: {instruction}
Language: English

Structure your response with clear sections using markdown:
- ## Simple Explanation
- ## Key Points
- ## Examples (if applicable)
- ## Important Questions
- ## Summary

Keep the tone educational and easy to understand for a student.
""".strip()

# ─────────────────────────────────────────────
# GENERATION
# ─────────────────────────────────────────────
if generate:
    if not api_key:
        st.warning("⚠️ Please enter your Gemini API key.")
    elif not topic.strip():
        st.warning("⚠️ Please enter a topic.")
    else:
        with st.spinner("Generating your notes..."):
            try:
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel("gemini-2.5-flash")

                prompt = build_prompt(topic.strip(), detail)
                response = model.generate_content(prompt)

                st.markdown('<div class="notes-card">', unsafe_allow_html=True)
                st.markdown(response.text)
                st.markdown('</div>', unsafe_allow_html=True)

                st.download_button(
                    label="⬇️ Download Notes (.txt)",
                    data=response.text,
                    file_name=f"notes_{topic.strip().replace(' ', '_')}.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"❌ Error: {e}")
