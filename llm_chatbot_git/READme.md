# 🌙 Moon Bot — ChatGPT-style Assistant (Streamlit + Hugging Face)

A simple, elegant chatbot built with **Python**, **Streamlit**, and the **Phi-3 Mini** model from Hugging Face.  
It provides a ChatGPT-like interface with message history, styled chat bubbles, and natural responses.

---

## 🚀 Features

✅ Chat interface similar to ChatGPT  
✅ Powered by [microsoft/Phi-3-mini-4k-instruct](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct)  
✅ Chat history (conversation memory) using `st.session_state`  
✅ Light, modern design with custom CSS  
✅ Supports both English and multilingual conversations  
✅ Easy to customize model, style, and behavior  

---

## 🧠 Requirements

Make sure you have **Python 3.9+** installed.

### Install dependencies
```bash
pip install streamlit torch transformers
If you’re using a GPU:


pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
▶️ Run the App
Save the code as app.py (or use the provided one) and run:


streamlit run app.py
Then open the link shown in your terminal (usually http://localhost:8501).

⚙️ How It Works
The app loads the Phi-3 model from Hugging Face via the transformers library.

Streamlit handles the user interface, message input, and display.

Chat history is stored in st.session_state.messages so the conversation context persists.

CSS custom styling gives user and assistant messages different colors and alignments.


moon-bot/
├── app.py
└── README.md


model_name = "microsoft/Phi-3-mini-4k-instruct"
You can replace it with any compatible Hugging Face model, e.g.:


model_name = "meta-llama/Meta-Llama-3-8B-Instruct"
🎨 Customize Style
Edit the CSS section at the top of the script:

.user-bubble { background-color: #DCF8C6; }
.assistant-bubble { background-color: #E9EBEE; }
Change colors, border radius, or add avatars to match your preferred style.

⚡ Optional: Run on GPU
To use GPU acceleration:

model = model.to("cuda")
torch_dtype=torch.float16
Make sure PyTorch is installed with CUDA support.

🧰 Troubleshooting
Issue	Possible Fix
Slow response	Use smaller models or run on GPU
Model not found	Make sure the Hugging Face model name is correct
Out of memory	Reduce max_new_tokens or switch to a smaller model

📜 License
MIT License © 2025 — Created by [Your Name]

🌐 Example Screenshot
(You can add a screenshot of the app UI here once it’s running.)

