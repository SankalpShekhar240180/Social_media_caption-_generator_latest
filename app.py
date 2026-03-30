import streamlit as st
import random

st.set_page_config(page_title="AI Caption Generator", page_icon="✨")

st.title("✨ Social Media Caption Generator")
st.write("This is a Generative AI style caption creator")

topic = st.text_input("Enter your topic:")

def generate_captions(topic):
    templates = [
        f"✨ Feeling the vibe of {topic}",
        f"🔥 Can't get enough of {topic}",
        f"Life is better with {topic} 💯",
        f"Moments powered by {topic} 💡",
        f"Just vibing with {topic} today 🌈",
        f"{topic} – because happiness starts here 💖",
        f"Another day, another {topic} moment 📸",
        f"Making memories with {topic} 💫"
    ]
    return random.sample(templates, 4)

if st.button("Generate Captions"):
    if topic.strip() == "":
        st.warning("Please enter a topic!")
    else:
        captions = generate_captions(topic)
        st.subheader("✨ Your Captions:")
        for i, cap in enumerate(captions):
            st.write(f"{i+1}. {cap}")
#py -m streamlit run app.py