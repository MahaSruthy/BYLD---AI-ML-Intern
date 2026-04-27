# AI Resume Analyzer & Interview Assistant

A Streamlit-based web application that helps users analyze their resumes and prepare for interviews using AI.

## Description

This project is an AI-powered resume analyzer and interview assistant built with Streamlit. It allows users to upload their resume (PDF format), extracts the text content, and provides an interactive chat interface to practice interview questions based on their resume.

## Features

- **PDF Resume Upload**: Easily upload and parse PDF resumes
- **Text Extraction**: Automatic extraction of text from PDF documents using pypdf
- **AI-Powered Chat**: Interactive interview practice with AI using Ollama (phi model)
- **Session Management**: Maintains chat history and resume content during the session
- **Warmup Mode**: Pre-loads the AI model for faster response times

## Installation

1. Clone the repository:
```bash
git clone https://github.com/MahaSruthy/BYLD---AI-ML-Intern.git
cd BYLD---AI-ML-Intern
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate the virtual environment:
- Windows: `.venv\Scripts\activate`
- Linux/Mac: `source .venv/bin/activate`

4. Install dependencies:
```bash
pip install streamlit pypdf ollama
```

5. Install and run Ollama:
```bash
# Install Ollama from https://ollama.ai
# Then pull the phi model:
ollama pull phi
```

## Usage

1. Start the Streamlit application:
```bash
streamlit run app.py
```

2. Open your browser and navigate to `http://localhost:8501`

3. Upload a PDF resume using the file uploader

4. Start chatting with the AI assistant to practice interview questions

## Requirements

- Python 3.8+
- Streamlit
- pypdf
- Ollama (with phi model)

## License

MIT License
