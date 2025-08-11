import os
import json
import streamlit as st
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Gen-Z Translator",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .stButton > button {
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: bold;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #FF5252, #26A69A);
    }
</style>
""", unsafe_allow_html=True)

# Check if OpenAI API key is available
if not os.getenv("OPENAI_API_KEY"):
    st.error("⚠️ **OpenAI API Key not found!** Please set your OPENAI_API_KEY environment variable in Streamlit Cloud.")
    st.info("To set up your API key:")
    st.markdown("""
    1. Go to [Streamlit Cloud](https://share.streamlit.io/)
    2. Connect your GitHub repository
    3. In the app settings, add your OpenAI API key as an environment variable
    4. Set the key name as: `OPENAI_API_KEY`
    5. Set the value as your actual OpenAI API key
    """)
    st.stop()

# Load slang dictionary
try:
    with open("slang_dict.json", "r") as f:
        slang_dict = json.load(f)
except FileNotFoundError:
    st.error("❌ slang_dict.json file not found!")
    st.stop()

# Initialize LLM
try:
    llm = OpenAI(openai_api_key=os.getenv("OPENAI_API_KEY"), model_name="gpt-3.5-turbo-instruct")
except Exception as e:
    st.error(f"❌ Error initializing OpenAI: {str(e)}")
    st.stop()

# Define Prompt Template
template = PromptTemplate(
    input_variables=["genz_text"],
    template="Translate this Gen-Z slang sentence into clear, formal English:\n\n'{genz_text}'\n\nFormal English translation:",
)

llm_chain = LLMChain(prompt=template, llm=llm)

def translate(genz_text):
    if not genz_text.strip():
        return "Please enter some text to translate."
    
    try:
        words = genz_text.lower().split()
        normalized_text = ' '.join([slang_dict.get(word, word) for word in words])

        response = llm_chain.invoke({"genz_text": normalized_text})
        return response['text'].strip()
    except Exception as e:
        return f"Translation error: {str(e)}"

# Main App UI
st.markdown('<h1 class="main-header">✨ Gen-Z Translator Agent 🤖</h1>', unsafe_allow_html=True)

# Sidebar for additional info
with st.sidebar:
    st.header("ℹ️ About")
    st.markdown("""
    This app translates Gen-Z slang into formal English using AI.
    
    **Features:**
    - 🤖 AI-powered translation
    - 📚 Built-in slang dictionary
    - 🚀 Quick example translations
    - 💫 Modern UI design
    """)
    
    st.header("🔧 Setup")
    st.markdown("""
    Make sure you have:
    - ✅ OpenAI API key configured
    - ✅ All dependencies installed
    """)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🎯 Enter Your Gen-Z Text")
    user_input = st.text_area(
        "Type your Gen-Z slang here 👇", 
        placeholder="bruh, that's lowkey fire no cap",
        height=100
    )
    
    if st.button("🚀 Translate Now", use_container_width=True):
        if user_input.strip():
            with st.spinner("🤖 AI is translating your Gen-Z slang..."):
                formal_translation = translate(user_input)
                st.success(f"**Formal English:** {formal_translation}")
        else:
            st.warning("Please enter some text to translate!")

with col2:
    st.subheader("💡 Quick Examples")
    examples = [
        "that's lowkey fire fr fr",
        "bruh stop cappin",
        "yo that movie hits different",
        "that food was mad good, no cap"
    ]
    
    for example in examples:
        if st.button(f"💬 {example[:30]}...", key=example):
            with st.spinner("Translating..."):
                formal_translation = translate(example)
                st.info(f"**Formal English:** {formal_translation}")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Built with ❤️ using Streamlit and OpenAI</p>
    <p>Deployed on Streamlit Cloud</p>
</div>
""", unsafe_allow_html=True)
