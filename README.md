# 📚 AI Book Recommendation Bot

A *Streamlit-based web app* that recommends books based on *author, genre, or mood* using an AI text generation model (GPT-2).

---

## 🚀 Features

* 🔎 Get book recommendations based on *Author, Genre, or Mood*
* 🤖 Uses Hugging Face’s *GPT-2 text generation model*
* 🧹 Extracts book titles from model output using regex
* ✨ Includes curated *popular picks* for quick suggestions

---

## ⚙ Installation

1. *Clone the repository*

   bash
   git clone https://github.com/yourusername/ai-book-recommendation.git
   cd ai-book-recommendation
   

2. *Create virtual environment* (recommended)

   bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   

3. *Install dependencies*

   bash
   pip install -r requirements.txt
   

4. *Run the app*

   bash
   streamlit run app.py
   

---

## 📦 Dependencies

* *Streamlit* – Interactive UI
* *Transformers* – Hugging Face model (GPT-2)
* *Regex (re)* – Extract book titles from generated text

Install manually if needed:

bash
pip install streamlit transformers


---

## 🛠 Project Structure


ai-book-recommendation/
│── app.py              # Main Streamlit app
│── requirements.txt    # Dependencies
│── README.md           # Project documentation


---

## 🔑 Usage

1. Run the app with streamlit run app.py
2. Select a *recommendation type* (Author, Genre, or Mood)
3. Enter the query (e.g., Agatha Christie, Romance, Happy)
4. Click *Get Recommendations* to view book suggestions
5. Explore *popular picks* for inspiration

---

## 🌍 Future Enhancements

* 📂 Integration with real book databases (Google Books API, Open Library)
* 🎯 More refined NLP for better extraction
* 📱 Mobile-optimized interface
* 🗂 Option to save recommendations

---

## 🙌 Credits

* Built with ❤ using *Streamlit* and *Hugging Face Transformers*

---

## 📜 License

MIT License © 2025 AI Book Recommendation Bot