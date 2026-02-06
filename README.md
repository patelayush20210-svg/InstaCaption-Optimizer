# 📸 InstaCaption Optimizer

A smart, AI-powered Instagram caption generator for photos and comments. Instantly create, edit, and refine engaging captions using Groq LLM—all in a beautiful, easy-to-use web app.

---

## 🚀 Features
- Generate captions from text or uploaded images
- Analyze image colors, brightness, and mood
- Extract hashtags and analyze comment sentiment
- Edit and refine captions with AI help
- Free to use (Groq API, no local AI required)
- Modern, user-friendly Streamlit UI

---

## 🖼️ Screenshots

<!-- Add screenshots/gifs here after deployment -->

---

## 📝 How to Run

1. Clone this repo and open the folder in VS Code or your terminal.
2. Add your Groq API key to a `.env` file:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Start the app:
   ```
   streamlit run app.py
   ```
5. The app will open in your browser. Use the tabs to generate and edit captions!

---

## 🌟 How it Works
- **Text Caption:** Enter a photo description and mood, get a smart caption, and edit/refine it.
- **Image Caption:** Upload an image, add comments/mood/location, get a caption based on image analysis and comment sentiment, and edit/refine it.
- **All AI is powered by Groq (llama-3.3-70b-versatile) for free, fast, and reliable results.**

---

## 🛠️ Tech Stack
- Python 3.13
- Streamlit (UI)
- Groq API (LLM)
- Pillow (image analysis)
- python-dotenv (secret management)

---

## 📢 About
Built by a BBA final year student to showcase practical AI for social media. Perfect for portfolios, demos, and sharing with friends!

---

## 📡 Deployment
- [ ] Deploy to Streamlit Cloud (instructions in-app and here after deployment)
- [ ] Add public link here

---

## 📬 Feedback & Contributions
Open to feedback, suggestions, and pull requests!

---

## 📈 Analytics
- [ ] Coming soon: "X captions generated so far!"

---

## License
MIT
