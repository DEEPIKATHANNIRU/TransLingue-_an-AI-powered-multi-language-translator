### TransLingua - AI-Powered Multi-Language Translator
Banner

TransLingua is a modern AI-based web application that enables seamless translation between multiple languages using advanced Large Language Models (LLMs). Built with Streamlit and Groq API, the app provides real-time translation with additional features like voice input and audio output.

## 🚀 Features
1. 🔤 Real-time text translation
2. 📂 File translation (.txt and .docx)
3. 🎤 Voice input translation
4. 🔊 Audio output using Text-to-Speech
55. 🌍 Multiple language support
6. 🎨 Clean and interactive UI
7. 🛠️ Technologies Used
### Python
Streamlit
LangChain
Groq API (LLM)
gTTS (Google Text-to-Speech)
SpeechRecognition
python-docx
📁 Project Structure
TransLingua/
│── main.py
│── requirements.txt
│── .env
│── img.jpg
│── logo1.png
## ⚙️ Setup Instructions
1. Clone the Repository
git clone <your-repo-link>
```cd TransLingua
```
2. Install Dependencies
```pip install -r requirements.txt
```
3. Setup Environment Variables
Create a .env file in the root folder and add:

GROQ_API_KEY=your_api_key_here
👉 Get API key from: https://console.groq.com/

4. Run the Application
```streamlit run main.py
```
5. Open in Browser
http://localhost:8501

### 💡 Use Cases
🌍 Global communication
🎓 Academic research translation
✈️ Travel assistance
📊 Business document translation
⚠️ Notes
Ensure Python 3.9+ is installed
Internet connection is required
For voice feature, PyAudio must be installed
### 📌 Future Enhancements
Auto language detection
Download translated files
UI improvements (modern design)
Deployment on cloud
### 🧑‍💻 Author
Deepak Gonu
B.Tech CSE Student

⭐ Acknowledgements
Groq API
Streamlit
LangChain
📜 License
This project is for educational
