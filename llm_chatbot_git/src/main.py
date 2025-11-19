import streamlit as st
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import torch

# -------------------------------
# ⚙️ Page configuration
# -------------------------------
st.set_page_config(
    page_title="Moon Bot",
    page_icon="🌙",
    layout="wide",
)

# -------------------------------
# 🎨 Custom CSS for Chat UI
# -------------------------------
st.markdown("""
<style>
.chat-bubble {
    padding: 0.8rem 1rem;
    border-radius: 1rem;
    margin: 0.3rem 0;
    max-width: 80%;
    word-wrap: break-word;
}
.user-bubble {
    background-color: #DCF8C6;
    color: black;
    align-self: flex-end;
}
.assistant-bubble {
    background-color: #E9EBEE;
    color: black;
    align-self: flex-start;
}
.chat-container {
    display: flex;
    flex-direction: column;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# 🧠 Load Model
# -------------------------------
@st.cache_resource
def load_model():
    model_name = "microsoft/Phi-3-mini-4k-instruct"
    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        torch_dtype=torch.float32,
        trust_remote_code=True
    )
    model = model.to("cpu")

    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    pipe = pipeline(
        "text-generation",
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=400,
        temperature=0.7,
        do_sample=True,
        pad_token_id=tokenizer.eos_token_id
    )
    return pipe

pipe = load_model()

# -------------------------------
# 💬 Chat History
# -------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🌙 Moon Bot — Phi-3 Chat Assistant")

# -------------------------------
# 📜 Display Chat History
# -------------------------------
for msg in st.session_state.messages:
    role = msg["role"]
    content = msg["content"]
    if role == "user":
        st.markdown(f"<div class='chat-container' style='align-items: flex-end;'><div class='chat-bubble user-bubble'>{content}</div></div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='chat-container' style='align-items: flex-start;'><div class='chat-bubble assistant-bubble'>{content}</div></div>", unsafe_allow_html=True)

# -------------------------------
# ✏️ User Input
# -------------------------------
prompt = st.chat_input("Type your message...")

if prompt:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user's bubble
    st.markdown(f"<div class='chat-container' style='align-items: flex-end;'><div class='chat-bubble user-bubble'>{prompt}</div></div>", unsafe_allow_html=True)

    # -------------------------------
    # 🤖 Generate Assistant Response
    # -------------------------------
    with st.spinner("Thinking..."):
        # Build conversation context
        conversation = ""
        for msg in st.session_state.messages:
            prefix = "User:" if msg["role"] == "user" else "Assistant:"
            conversation += f"{prefix} {msg['content']}\n"
        conversation += "Assistant:"

        # Generate response
        output = pipe(conversation)[0]["generated_text"]
        response = output.split("Assistant:")[-1].strip()

    # Display assistant bubble
    st.markdown(f"<div class='chat-container' style='align-items: flex-start;'><div class='chat-bubble assistant-bubble'>{response}</div></div>", unsafe_allow_html=True)

    # Save assistant message
    st.session_state.messages.append({"role": "assistant", "content": response})

    st.rerun()
