# CSV Q&A Agent

A natural-language interface for querying multiple CSV files. Ask questions in plain English—no SQL or pandas code required.

---

## Overview

The system automatically:

1. **Understands** your question
2. **Selects** the correct CSV tables (LLM Manager Agent)
3. **Executes** logic on selected CSVs (PandasAI)
4. **Summarizes** results (LLM Summarization Agent)
5. **Displays** answers in a Gradio chat UI

Perfect for non-technical users exploring data through conversation.

---

## Demo

**📹 Watch the demo:** [Google Drive Video](https://drive.google.com/file/d/10ObI8SNUM0DlreTEI04gyZBQ0kozxeYt/view?usp=sharing)

---

## Installation
```bash
# Clone the repository
git clone <your-repo-url>
cd simple_csv_agent

# Install dependencies
pip install -r requirements.txt
```

### Configure Environment

Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_api_key
OPENAI_MODEL_NAME=gpt-4o-mini
OPENAI_BASE_URL=https://api.openai.com/v1
```

---

## Usage
```bash
# Start the application
python app.py
```

Open your browser to: **http://127.0.0.1:7860**

---

## Features

- ✅ Multi-CSV support
- ✅ Natural language queries
- ✅ Automatic table selection
- ✅ AI-powered summarization
- ✅ Interactive chat interface

---

## Requirements

- Python 3.10+
- OpenAI API key
- See `requirements.txt` for package dependencies