# 🤖 IIITD-Bot

A multimodal **Retrieval-Augmented Generation (RAG)** chatbot designed to provide comprehensive, context-aware institutional information about **Indraprastha Institute of Information Technology, Delhi (IIITD)**.

The system integrates **text and speech inputs** with modern large language models (LLMs) to enhance accessibility and improve academic information retrieval.

---

## 🚀 Overview

IIITD-Bot enables users to query institutional information through:

- 📝 Text-based queries  
- 🎙 Speech-based input (speech recognition integration)  

The chatbot retrieves relevant contextual information and uses generative models such as:

- Claude  
- Gemini  
- OpenAI models  

to produce coherent, contextually relevant responses.

The system (HydeClaude) was evaluated against baseline approaches and demonstrated superior performance across:

- **Average Precision**
- **Average Recall**
- **F1 Score**

---

## 🧠 System Architecture

1. **User Input (Text / Speech)**
2. **Speech-to-Text Processing (if applicable)**
3. **Context Retrieval (RAG pipeline)**
4. **LLM-Based Response Generation**
5. **Evaluation & Feedback Analysis**

---

## ✨ Key Features

- Multimodal query support (text + speech)
- Retrieval-Augmented Generation pipeline
- Multi-LLM support (Claude, Gemini, OpenAI)
- Context-aware institutional Q&A
- Evaluation framework using precision, recall, F1
- User-centric feedback analysis

---

## 📂 Repository Structure

```
.
├── frontend.py          # Streamlit-based chatbot UI
├── scraper.py           # Data extraction scripts
├── notebooks/           # Experimentation & evaluation notebooks
├── datasets/            # Institutional data (PDFs/CSV)
├── results/             # Evaluation metrics and analysis
└── requirements.txt     # Dependencies
```

---

## ⚙️ Installation & Setup

```bash
git clone https://github.com/Nishaant-Rastogi/IIITD-Bot.git
cd IIITD-Bot

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run frontend.py
```

---

## 📊 Evaluation

The chatbot (HydeClaude) was evaluated against baseline retrieval systems and demonstrated improved:

- Precision
- Recall
- F1 Score

User feedback analysis highlighted improvements in:

- Answer coverage  
- Contextual correctness  
- Perceived response quality  

---

## 🎯 Research Contribution

This project enhances accessibility and user experience in academic information systems by combining:

- Retrieval-Augmented Generation  
- Multimodal input processing  
- User-centric evaluation metrics  

It contributes to improving communication and engagement within educational institutions.

---

## 🔮 Future Improvements

- Fine-tuned domain-specific LLM  
- Improved retrieval ranking strategies  
- Expanded institutional dataset coverage  
- Deployment as a scalable cloud service  

---

## 📜 License

MIT License
