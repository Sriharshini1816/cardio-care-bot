# ❤️ Cardio Care Bot

An AI-powered heart health assistant built with **Python**, **Streamlit**, and **Google Gemini AI** that helps users monitor cardiovascular health, analyze medical reports, calculate heart risk scores, receive medication reminders, and obtain personalized heart health guidance.

> **Disclaimer:** This application is intended for educational and informational purposes only. It is **not** a substitute for professional medical advice, diagnosis, or treatment.

---

## 📌 Features

### 👤 Patient Profile
- Store patient information
- Record medical conditions
- Save procedure history
- Persistent local storage using JSON

### 🤖 AI Smart Heart Assistant
- Ask heart health related questions
- Personalized responses using Google Gemini AI
- Preventive care recommendations
- General heart health guidance

### 📄 AI Medical Report Analyzer
- Upload ECG reports
- Upload blood reports
- Upload discharge summaries
- Paste report text for analysis
- AI-generated summaries in simple language

### ❤️ Heart Risk Score Calculator
Calculates heart disease risk based on:
- Age
- Diabetes
- Hypertension
- High Cholesterol
- Smoking status

Risk Categories:
- 🟢 Low Risk
- 🟡 Moderate Risk
- 🔴 High Risk

---

### 🚨 Emergency Detection
Detects potentially dangerous symptoms such as:
- Chest pain
- Breathlessness
- Fainting
- Excessive sweating

Provides immediate warning messages when serious symptoms are detected.

---

### 💊 Medicine Reminder
- Add medication reminders
- Daily reminder notifications
- Store reminder schedules locally

---

### 🌿 Daily Heart Health Tips
Displays random daily health tips including:
- Healthy diet
- Exercise
- Sleep
- Stress management
- Lifestyle improvements

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend |
| Streamlit | Web Application |
| Google Gemini API | AI Assistant |
| Pillow | Image Processing |
| python-dotenv | Environment Variables |
| JSON | Local Data Storage |

---

## 📂 Project Structure

```
CardioCareBot/
│
├── app.py
├── utils.py
├── data.json
├── .env
├── requirements.txt
├── README.md
└── assets/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/CardioCareBot.git

cd CardioCareBot
```

---

### 2. Create Virtual Environment (Optional)

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Create a `.env` file

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

### 5. Run the Application

```bash
streamlit run app.py
```

---

## 📦 Required Libraries

```text
streamlit
google-genai
python-dotenv
Pillow
```

Install manually if needed:

```bash
pip install streamlit google-genai python-dotenv pillow
```

---

## 🚀 How It Works

1. Create a patient profile.
2. Ask health-related questions using the AI assistant.
3. Upload medical reports for AI analysis.
4. Calculate heart disease risk.
5. Detect emergency symptoms.
6. Set medication reminders.
7. Receive daily heart health tips.

---

## 📸 Application Modules

- 🏠 Home
- 👤 Patient Profile
- 📄 Report Analyzer
- 🤖 Smart Chat
- ❤️ Risk Score Calculator
- 🚨 Emergency Detection
- 💊 Medicine Reminder
- 🌿 Daily Health Tips

---

## 🔒 Data Storage

The application stores:
- Patient Profile
- Medicine Reminders
- Health Logs

using local **JSON** storage for persistence.

---

## 🔮 Future Improvements

- Mobile application
- Wearable device integration
- Real-time ECG monitoring
- Cloud database
- Doctor consultation integration
- Voice assistant
- Multilingual support
- Advanced AI risk prediction

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new feature branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📄 License

This project is developed for educational and academic purposes.

---

## 👩‍💻 Author

**Ponnam Sriharshini**

Computer Science Student

Passionate about AI, Healthcare Technology, and Intelligent Software Development.

---

## ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub.
