import streamlit as st
from google import genai
from PIL import Image

st.set_page_config(page_title="Pasar Ilmu", page_icon="📚")
st.title("📚 Pasar Ilmu")
st.subheader("Democratizing SPM & STPM revision for every student.")

# Automatically fetch key from Streamlit Secrets, with optional sidebar fallback
api_key = st.secrets.get("GEMINI_API_KEY", "")

# Optional sidebar input if someone wants to use their own key
user_key = st.sidebar.text_input("Gemini API Key (Optional)", value="", type="password")
if user_key:
    api_key = user_key

uploaded_file = st.file_uploader("Upload a photo of handwritten notes or a tough SPM question:", type=["jpg", "png", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Document", use_container_width=True)
    
    if st.button("🔍 Explain Step-by-Step"):
        if not api_key:
            st.error("API Key not found. Please add GEMINI_API_KEY to Streamlit Secrets!")
        else:
            with st.spinner("Gemini is analyzing your document..."):
                try:
                    client = genai.Client(api_key=api_key)
                    prompt = """
                    You are an encouraging, expert Malaysian SPM/STPM study tutor.
                    1. Extract and read the handwritten notes or question from the image.
                    2. Break down the solution step-by-step.
                    3. Explain the concepts in simple Bahasa Melayu or natural Malaysian English.
                    """
                    response = client.models.generate_content(
                        model="gemini-3.6-flash",
                        contents=[image, prompt]
                    )
                    st.success("Analysis Complete!")
                    st.markdown(response.text)
                except Exception as e:
                    st.error(f"Error: {e}")
