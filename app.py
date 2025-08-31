import streamlit as st
from transformers import pipeline
import re

# Page Config
st.set_page_config(page_title="AI Book Recommendation Bot", page_icon="📚")
st.title("📚 AI Book Recommendation Bot")

st.write("Ask me about authors, genres, or moods, and I'll recommend some books for you!")

# Recommendation type options
recommendation_type = st.selectbox("What would you like recommendations based on?", 
                                   ["Author", "Genre", "Mood"])

# Input from user
user_query = st.text_input(f"Enter {recommendation_type} name:")

# Load text generation model (local)
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="gpt2")

generator = load_model()

# Recommendation Button
if st.button("Get Recommendations"):
    if user_query.strip():
        with st.spinner(f"Finding books related to {user_query}..."):
            # Prompt to make model output ONLY book titles
            prompt = f"List 5 famous book titles related to {recommendation_type.lower()} '{user_query}':\n1."
            
            response = generator(prompt, max_length=80, do_sample=True, top_k=50, temperature=0.7)
            raw_text = response[0]['generated_text']

            # Extract lines that look like book names
            books = re.findall(r'\d+\.\s*([^\n]+)', raw_text)
            
            if books:
                st.success("📖 Recommended Books:")
                for book in books[:5]:
                    st.write(f"- {book.strip()}")
            else:
                st.warning("Could not extract book names properly. Try again!")
    else:
        st.warning("Please enter something first!")

# Common Suggestions Section
st.subheader("✨ Popular Picks for Inspiration:")
if recommendation_type == "Author":
    st.write("- William Shakespeare → Hamlet, Macbeth, Othello")
    st.write("- Agatha Christie → Murder on the Orient Express, And Then There Were None")
    st.write("- J.K. Rowling → Harry Potter Series")
elif recommendation_type == "Genre":
    st.write("- Mystery → Gone Girl, The Girl with the Dragon Tattoo")
    st.write("- Romance → Pride and Prejudice, The Notebook")
    st.write("- Science Fiction → Dune, Foundation")
elif recommendation_type == "Mood":
    st.write("- Happy → Anne of Green Gables, Little Women")
    st.write("- Dark → 1984, Brave New World")
    st.write("- Motivational → Atomic Habits, The Power of Now")