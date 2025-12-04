import streamlit as st
from openai import OpenAI

# Page Setup
st.set_page_config(page_title="AI Blog Generator", page_icon="✍️")

st.title("✍️ AI Blog Post Generator")
st.write("Topic lakho ane magic juo!")

# Sidebar for API Key (Suraksha mate)
api_key = st.sidebar.text_input("Tamari OpenAI API Key ahiya nakho", type="password")

# User Input
topic = st.text_input("Blog no Topic (Vishay) lakho:", placeholder="Ex: How to earn money online")
tone = st.selectbox("Tone select karo:", ["Professional", "Funny", "Casual", "Inspirational"])

# Button
if st.button("Blog Generate Karo"):
    if not api_key:
        st.error("Please tamari API Key sidebar ma nakho.")
    elif not topic:
        st.warning("Please koi Topic lakho.")
    else:
        try:
            # OpenAI Client Setup
            client = OpenAI(api_key=api_key)

            with st.spinner('AI tamaro blog lakhi rahyu che...'):
                prompt = f"Write a {tone} blog post about {topic}. Make it engaging and around 300 words."

                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}]
                )

                result = response.choices[0].message.content
                st.success("Tamaro Blog taiyar che!")
                st.markdown(result)

        except Exception as e:
            st.error(f"Error aavyo: {e}")

st.markdown("---")
st.caption("Built for earning money with AI")
