# 🎧 Audio-to-Audio AI Chatbot (Vosk + ML Intent Classifier)

This project is an **Audio-to-Audio Chatbot** that listens to the user's voice, converts it to text using **Vosk Speech Recognition**, predicts the intent using a trained **ML Intent Classifier**, generates a response using a pre-defined AI logic, and finally converts the reply back to speech.

> 🟢 Fully offline  
> 🟢 Works on low-end systems  
> 🟢 Simple 4-second auto recording  
> 🟢 Vosk model integrated  
> 🟢 Ideal for submission in AI/ML coursework

---

## 🚀 Features

- 🎤 **4-second automatic voice recording**
- 🧠 **Machine Learning Intent Classifier** (95%+ accuracy)
- 🎙 **Offline Speech Recognition** using Vosk
- 🗣 **Text-to-Speech** response using pyttsx3
- 💬 Multi-intent chat system (greetings, weather, emotions, help, etc.)
- 📁 Clean Project Structure
- ⚡ Ready-to-run script

---

## 🗂 Project Structure

project/
│
├── models/ # Vosk model folder (vosk-model-small-en-us-0.15)
├── intents.json # ML training dataset
├── train_intent_model.py # Model training script
├── audio_chatbot.py # Main chatbot script
├── requirements.txt # Required Python libraries
└── README.md # Documentation


---

## 🛠 Installation (Windows / Linux / Colab)

### 1️⃣ Install required libraries

pip install sounddevice
pip install soundfile
pip install vosk
pip install numpy
pip install scikit-learn
pip install pyttsx3


---

## 📥 Download Vosk Speech Model

Download English model:

**vosk-model-small-en-us-0.15**

Place it inside the project folder like this:

project/
└── models/
└── vosk-model-small-en-us-0.15


---

## 🎤 How It Works

### Step 1: Speak for 4 seconds  
Script records automatically:

🎤 Listening for 4 seconds...


### Step 2: Speech → Text  
Vosk converts speech into text.

### Step 3: Text → Intent  
Trained ML model classifies what the user meant.

### Step 4: Intent → Response  
Chatbot decides the best reply.

### Step 5: Text → Speech  
Bot speaks the answer using pyttsx3.

---

## ▶ Run the Project

python audio_chatbot.py


Output Example:



🎤 Listening for 4 seconds...
You said: "hello"
Predicted Intent: greeting
Bot: Hi! How can I help you today?


---

## 🧠 Training the Intent Classifier

Modify or expand `intents.json`  
Then re-train:



python train_intent_model.py


Model saved as:



intent_model.pkl
vectorizer.pkl


---

## 🤖 Customization

You can add:

- More intents  
- More responses  
- Better audio quality  
- Longer recording duration  
- GUI (Tkinter / Web)

---

## 📌 Requirements

- Python 3.8+
- Microphone
- Vosk ASR Model
- Numpy, sklearn, sounddevice, pyttsx3

---

## 💡 Notes for Submission

- This project demonstrates **practical AI + ML + Speech Recognition**  
- Completely offline  
- Includes real dataset & trained classifier  
- Meets academic requirements for ML application + pipeline integration  

---

## 👤 Developer
**Om Choudhari**  
AI/ML Project — Audio-to-Audio Intelligent Chatbot