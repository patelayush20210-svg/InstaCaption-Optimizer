
import streamlit as st
from src.caption_engine import (
    generate_caption,
    analyze_image,
    analyze_comments,
    generate_caption_from_image_and_comments
)

import os
from src.caption_engine import client

# Use Groq for LLM caption refinement
def simple_llm_caption(prompt):
    try:
        message = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.3-70b-versatile",
        )
        return message.choices[0].message.content.strip()
    except Exception as e:
        if "401" in str(e) or "api_key" in str(e).lower():
            st.error("❌ Invalid or missing Groq API key. Please check your .env file and restart the app.")
        else:
            st.error(f"LLM Error: {e}")
        return ""
from PIL import Image


# Set Streamlit page config FIRST
st.set_page_config(
    page_title="InstaCaption Optimizer",
    page_icon="📸",
    layout="centered",
    initial_sidebar_state="expanded"
)


# --- About Section ---
st.markdown("""
<div style='background: linear-gradient(90deg, #f9d423 0%, #ff4e50 100%); padding: 1.5rem; border-radius: 12px; margin-bottom: 1.5rem;'>
<h1 style='color: #222; margin-bottom: 0.5rem;'>📸 InstaCaption Optimizer</h1>
<p style='color: #333; font-size: 1.1rem;'>
<b>AI-powered Instagram caption generator for photos and comments.</b><br>
Upload a photo, add comments, and instantly create, edit, and refine engaging captions using Groq LLM.<br>
<span style='color: #ff4e50;'>Free, fast, and fun!</span>
</p>
</div>
""", unsafe_allow_html=True)

with st.expander("ℹ️ How it works / About", expanded=False):
    st.markdown("""
    **Features:**
    - Generate captions from text or uploaded images
    - Analyze image colors, brightness, and mood
    - Extract hashtags and analyze comment sentiment
    - Edit and refine captions with AI help
    - Free to use (Groq API, no local AI required)
    - Modern, user-friendly Streamlit UI
    
    **How to use:**
    1. Use the tabs below to choose Text or Image mode.
    2. Enter your details, generate a caption, and edit/refine as you like!
    3. Save or copy your final caption for Instagram.
    """)

tab1, tab2 = st.tabs(["Text Caption", "Image Caption"])

# --- Text Caption Tab ---
with tab1:
    st.header("Text Mode")
    photo_description = st.text_input("Describe your photo:")
    mood = st.text_input("Mood:")
    if st.button("Generate Text Caption"):
        if not photo_description.strip():
            st.warning("Please describe your photo!")
        elif not os.getenv("GROQ_API_KEY"):
            st.error("❌ Groq API key not found. Please add it to your .env file and restart the app.")
        else:
            with st.spinner("Generating caption..."):
                try:
                    prompt = f"Photo Description: {photo_description}\nMood: {mood}\nCreate a short, engaging Instagram caption with 3-5 emojis, under 150 characters."
                    caption = simple_llm_caption(prompt)
                    if not caption:
                        st.stop()
                    st.success("Your Caption:")
                    st.markdown(caption)
                    # Editable caption
                    edited_caption = st.text_input("Edit your caption:", value=caption)
                    if st.button("Save Caption"):
                        # Optionally, let Groq refine the edited caption
                        refine_prompt = f"Improve this Instagram caption, keep it short and engaging, add 3-5 emojis, under 150 characters.\nCaption: {edited_caption}"
                        refined_caption = simple_llm_caption(refine_prompt)
                        if not refined_caption:
                            st.stop()
                        st.success(f"Final Caption: {refined_caption}")
                except Exception as e:
                    st.error(f"Error: {e}")

# --- Image Caption Tab ---
with tab2:
    st.header("Image Mode")
    uploaded_image = st.file_uploader("Upload an image (JPG/PNG)", type=["jpg", "jpeg", "png"])
    if uploaded_image:
        st.image(uploaded_image, caption="Preview of your uploaded image", use_column_width=True)
    comments = st.text_area("Paste Instagram comments (optional)")
    mood2 = st.text_input("Mood for image caption:")
    user_hint = st.text_input("Place/Location hint (optional):")
    if st.button("Generate Image Caption"):
        if not uploaded_image:
            st.warning("Please upload an image!")
        elif not os.getenv("GROQ_API_KEY"):
            st.error("❌ Groq API key not found. Please add it to your .env file and restart the app.")
        else:
            with st.spinner("Analyzing image and comments..."):
                try:
                    # Analyze image
                    analysis = analyze_image(uploaded_image)
                    st.subheader("Image Analysis")
                    st.write(analysis)
                    # Analyze comments
                    if comments.strip():
                        comments_analysis = analyze_comments(comments)
                    else:
                        comments_analysis = {
                            "hashtags": [],
                            "hashtag_count": 0,
                            "sentiment": {"type": "NEUTRAL", "analysis": "No comments provided."},
                            "comment_lines": 0,
                            "raw_comments": ""
                        }
                    st.subheader("Comments Analysis")
                    st.write(comments_analysis)
                    # Generate combined caption
                    place, caption, insights = generate_caption_from_image_and_comments(
                        analysis, comments_analysis, mood2, user_hint
                    )
                    if not caption:
                        st.stop()
                    st.success("Your Smart Caption:")
                    st.markdown(caption)
                    st.info(f"Place/Landmark: {place}")
                    st.markdown(insights)
                    # Editable caption
                    edited_caption_img = st.text_input("Edit your caption:", value=caption)
                    if st.button("Save Image Caption"):
                        refine_prompt_img = f"Improve this Instagram caption, keep it short and engaging, add 3-5 emojis, under 150 characters.\nCaption: {edited_caption_img}"
                        refined_caption_img = simple_llm_caption(refine_prompt_img)
                        if not refined_caption_img:
                            st.stop()
                        st.success(f"Final Caption: {refined_caption_img}")
                except Exception as e:
                    st.error(f"Error: {e}")

