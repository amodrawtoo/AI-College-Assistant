import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Classmate AI Tutor", page_icon="📚")
st.title("📚 Classmate AI Study Buddy")


@st.cache_resource
def get_client():
    return genai.Client(api_key=st.secrets["GEMINI_API_KEY"])


client = get_client()


@st.cache_resource
def load_class_pdfs():
    uploaded_files = []
    pdf_folder = "pdfs"
    if os.path.exists(pdf_folder):
        for filename in os.listdir(pdf_folder):
            if filename.lower().endswith(".pdf"):
                file_path = os.path.join(pdf_folder, filename)
                uploaded_file = client.files.upload(file=file_path)
                uploaded_files.append(uploaded_file)
    return uploaded_files


class_pdfs = load_class_pdfs()

with st.sidebar:
    st.header("Study Settings")
    subject = st.selectbox(
        "Choose a subject:",
        ["General / All Subjects", "Prompt Engineering", "Math", "Science", "History", "Computer Science"],
    )
    st.write(f"Loaded **{len(class_pdfs)}** answer key PDF(s).")
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.session_state.chat = None
        st.session_state.pdfs_sent = False
        st.rerun()

system_rules = (
    f"You are a friendly AI study assistant helping classmates with {subject}. "
    "Use the attached PDF answer keys and study notes as your primary source of truth. "
    "When a classmate asks a question, check the PDFs first and explain the answer clearly step-by-step. "
    "If the answer is not in the PDFs, say so briefly and then help them using your general knowledge."
)

# Valid Gemini models with automatic fallback
MODELS = ["gemini-3.8-flash", "gemini-3-flash-preview"]

if "messages" not in st.session_state:
    st.session_state.messages = []
if "pdfs_sent" not in st.session_state:
    st.session_state.pdfs_sent = False
if "active_model" not in st.session_state:
    st.session_state.active_model = MODELS[0]
if "current_subject" not in st.session_state:
    st.session_state.current_subject = subject

# Recreate chat session if subject changes or chat is uninitialized
if (
    "chat" not in st.session_state
    or st.session_state.chat is None
    or st.session_state.current_subject != subject
):
    st.session_state.current_subject = subject
    st.session_state.active_model = MODELS[0]
    st.session_state.pdfs_sent = False
    st.session_state.chat = client.chats.create(
        model=st.session_state.active_model,
        config=types.GenerateContentConfig(system_instruction=system_rules),
    )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input(f"Ask a {subject} question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Attach PDFs on the first message of the session
    if not st.session_state.pdfs_sent and class_pdfs:
        message_content = [*class_pdfs, prompt]
    else:
        message_content = prompt

    response = None
    last_error = None

    with st.spinner("Reading study guide and thinking..."):
        for model_name in MODELS:
            try:
                if st.session_state.active_model != model_name:
                    st.session_state.active_model = model_name
                    st.session_state.chat = client.chats.create(
                        model=model_name,
                        config=types.GenerateContentConfig(system_instruction=system_rules),
                    )
                    if class_pdfs:
                        message_content = [*class_pdfs, prompt]

                response = st.session_state.chat.send_message(message_content)
                st.session_state.pdfs_sent = True
                break
            except Exception as e:
                last_error = e
                continue

    if response:
        with st.chat_message("assistant"):
            st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
    else:
        st.warning(f"⏳ Servers are busy right now ({last_error}). Please try again in a few seconds!")
        st.session_state.messages.pop()
