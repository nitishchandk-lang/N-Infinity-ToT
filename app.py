import streamlit as st
import google.generativeai as genai

# --- PAGE STYLING (Minimalist Dark Mode) ---
st.set_page_config(page_title="N-Infinity ToT", layout="centered")
st.markdown("""
    <style>
    body, .stApp { background-color: #050505; color: #e0e0e0; }
    h1, h2, h3 { color: #00ffcc; font-family: 'Courier New', monospace; }
    .stTextInput>div>div>input { background-color: #111; color: #00ffcc; border: 1px solid #333; }
    .stTextArea>div>div>textarea { background-color: #111; color: #00ffcc; border: 1px solid #333; }
    .stButton>button { border: 1px solid #00ffcc; background-color: transparent; color: #00ffcc; width: 100%; }
    .stButton>button:hover { background-color: #00ffcc; color: #000; }
    </style>
    """, unsafe_allow_html=True)

# --- API SETUP ---
# It looks for the key in Streamlit Secrets
api_key = st.secrets.get("GEMINI_API_KEY") 
if api_key:
    genai.configure(api_key=api_key)
else:
    st.warning("Please add your GEMINI_API_KEY to Streamlit Secrets.")

st.title("🌲 N-Infinity: Tree of Thought")
st.caption("Personalized Quant & Life Advisor")

# --- PERSONAL CONTEXT ---
# This is your data injected into every prompt
USER_CONTEXT = """
Context about the user:
- Name: Nitishchand
- Current Status: On a road trip to Goa.
- Trading Style: Nifty 50 option buyer, relies on momentum breakouts (Inside Bar/ORB).
- Risk Rule: Uses a dynamic 8-lot multiplier scaling system.
- Aesthetics: Prefers minimalist, dark mode, and Wong Kar-wai style visuals.
- Home: Renovating a house in Imphal using solid teak wood and blue-grey marble.
"""

# --- TOT PROMPT ENGINEERING ---
tot_system_prompt = f"""
You are a 'Tree of Thought' advisor. 
{USER_CONTEXT}

When given a problem, you must output your response in exactly 3 steps:
1. [BRANCHES]: Generate 3 completely different paths or solutions.
2. [CRITIQUE]: Evaluate each branch strictly against the user's personal context and rules (e.g., the 8-lot rule, location, aesthetic).
3. [FINAL DECISION]: Select the single best path and explain why it fits the user best right now.
"""

# --- USER INTERFACE ---
user_query = st.text_area("What is the situation?", placeholder="e.g., Should I trade an Inside Bar breakout right now on 5G internet?")

if st.button("Initialize Thought Tree"):
    if not user_query:
        st.error("Please enter a situation.")
    elif not api_key:
        st.error("API Key missing.")
    else:
        with st.spinner("Branching thoughts..."):
            try:
                model = genai.GenerativeModel('gemini-1.5-pro-latest')
                response = model.generate_content(f"{tot_system_prompt}\n\nProblem: {user_query}")
                
                # Display the result elegantly
                st.markdown("### Reasoning Engine Output")
                st.write(response.text)
            except Exception as e:
                st.error(f"An error occurred: {e}")
