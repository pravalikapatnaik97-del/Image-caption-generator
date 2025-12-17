from google import genai
from google.genai import types
import streamlit as st
st.title("IMAGE CONTENT")
def answer(image):
    image_bytes = image.read()
    st.image(image_bytes)
    client = genai.Client(api_key= "AIzaSyBzzexx48wsaHtpAPCYaXdNlXMOtTm29BY")
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[
        types.Part.from_bytes(
            data=image_bytes,
            mime_type=image.type ,
        ),
        '''You are an expert in minimal aesthetic captions.
        Follow the rules:
        - Give few captions only but must be important.
        - Write whatever in the image in short & crisp lines.
        - Each caption must be soft, and aesthetic.
        - Add one bold mood title for each caption.
        - Not much elongated sentences.           
        '''
        ]
    )
    return response
image = st.file_uploader("Upload a image to generate a caption", type=["jpg", "jpeg", "png"])
if st.button("CREATE CAPTION"):
    if image:
        with st.spinner("Analyzing the file..."):
            result = answer(image)
            st.write(result.text)
    else:
        st.warning("⚠️ PLEASE UPLOAD A FILE FOR FURTHER STEPS.")