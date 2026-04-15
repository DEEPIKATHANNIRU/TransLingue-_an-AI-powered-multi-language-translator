import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from gtts import gTTS
import base64
from io import BytesIO
import os
from dotenv import load_dotenv
import speech_recognition as sr
import docx

# Load environment variables
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

st.write("App Loaded Successfully")

# Background Image Function
@st.cache_data
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_png_as_page_bg(png_file):
    bin_str = get_base64_of_bin_file(png_file)
    page_bg_img = f"""
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{bin_str}");
        background-size: cover;
        background-position: center;
    }}
    </style>
    """
    st.markdown(page_bg_img, unsafe_allow_html=True)

# Set Background
set_png_as_page_bg('img.jpg')

# Sidebar
st.sidebar.image("logo1.png", use_column_width=True)
st.sidebar.title("Navigation")

menu_options = [
    "Real-Time Language Translation",
    "File Upload and Translation",
    "Voice Input Translation"
]
menu_selection = st.sidebar.radio("Pick and Choose", menu_options)

# Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a language translator. Translate the following text from {source_language} to {target_language}."),
        ("user", "Text: {text}")
    ]
)

# Initialize Model ONCE
groqApi = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    groq_api_key=groq_api_key
)

outputparser = StrOutputParser()
chainSec = prompt | groqApi | outputparser

# Language Dictionary
language_codes = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Chinese": "zh",
    "Japanese": "ja",
    "Korean": "ko",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Arabic": "ar",
    "Hindi": "hi"
}

# Language Selection
st.header("🌐 Select Languages")
languages = list(language_codes.keys())

source_language = st.selectbox("Select Source Language", languages)
target_language = st.selectbox("Select Target Language", languages)

# -------------------------------
# 1. TEXT TRANSLATION
# -------------------------------
if menu_selection == "Real-Time Language Translation":

    st.title("📝 Text Translation")

    inputText = st.text_input("Enter text to translate")

    if st.button("Translate"):
        if inputText:
            translation = chainSec.invoke({
                'source_language': source_language,
                'target_language': target_language,
                'text': inputText
            })

            st.subheader("Translated Text:")
            st.success(translation)

            # Audio
            tts = gTTS(text=translation, lang=language_codes[target_language])
            audio_buffer = BytesIO()
            tts.write_to_fp(audio_buffer)
            audio_buffer.seek(0)

            st.audio(audio_buffer.read(), format="audio/mp3")

        else:
            st.warning("Please enter text")

# -------------------------------
# 2. FILE TRANSLATION
# -------------------------------
elif menu_selection == "File Upload and Translation":

    st.title("📂 File Translation")

    uploaded_file = st.file_uploader("Upload .txt or .docx file", type=["txt", "docx"])

    if uploaded_file:
        if uploaded_file.name.endswith(".txt"):
            content = uploaded_file.read().decode("utf-8")
        else:
            doc = docx.Document(uploaded_file)
            content = "\n".join([para.text for para in doc.paragraphs])

        st.text_area("File Content", content, height=200)

        if st.button("Translate File"):
            translation = chainSec.invoke({
                'source_language': source_language,
                'target_language': target_language,
                'text': content
            })

            st.subheader("Translated Content:")
            st.success(translation)

            tts = gTTS(text=translation, lang=language_codes[target_language])
            audio_buffer = BytesIO()
            tts.write_to_fp(audio_buffer)
            audio_buffer.seek(0)

            st.audio(audio_buffer.read(), format="audio/mp3")

# -------------------------------
# 3. VOICE TRANSLATION
# -------------------------------
elif menu_selection == "Voice Input Translation":

    st.title("🎤 Voice Translation")

    recognizer = sr.Recognizer()

    if st.button("Start Recording"):
        try:
            with sr.Microphone() as source:
                st.info("Speak now...")
                audio = recognizer.listen(source)

            inputText = recognizer.recognize_google(audio)
            st.write("You said:", inputText)

            translation = chainSec.invoke({
                'source_language': source_language,
                'target_language': target_language,
                'text': inputText
            })

            st.subheader("Translated Text:")
            st.success(translation)

            tts = gTTS(text=translation, lang=language_codes[target_language])
            audio_buffer = BytesIO()
            tts.write_to_fp(audio_buffer)
            audio_buffer.seek(0)

            st.audio(audio_buffer.read(), format="audio/mp3")

        except Exception as e:
            st.error(f"Error: {e}")