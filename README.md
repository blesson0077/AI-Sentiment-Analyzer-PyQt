# AI Sentiment Analyzer – PyQt Desktop Application

A professional AI-powered desktop application built using **Python, PyQt5, and HuggingFace Transformers**.  
The application provides real-time sentiment analysis through a clean graphical user interface and demonstrates real-world AI deployment on Windows.

---

## 🚀 Features

- Desktop GUI built with PyQt5
- Real-time sentiment analysis (Positive / Negative / Neutral)
- Powered by a HuggingFace Transformer model
- Lazy-loaded AI model for faster startup
- Packaged as a Windows executable using PyInstaller
- Runs without requiring Python installation on the target machine

---

## 🏗️ Architecture Overview


- `app.py` handles the GUI and user interaction
- `model.py` handles AI inference logic
- Clear separation of UI and business logic (industry-standard practice)

---

## 🤖 AI Model Details

- Framework: HuggingFace Transformers
- Model: `distilbert-base-uncased-finetuned-sst-2-english`
- Execution mode: CPU-only
- Model loading strategy: Lazy loading (model loads on first inference)

Lazy loading avoids long startup times and prevents DLL initialization issues in frozen executables.

---

## 📦 Packaging Strategy

The application is packaged using **PyInstaller in `--onedir` mode**.

### Why `--onedir` instead of `--onefile`?

AI frameworks like PyTorch rely on native C++ DLLs, which are unstable in `--onefile` mode on Windows.  
For stability, performance, and reliability, `--onedir` is the recommended approach for AI-powered desktop applications.

---

## 🛠️ Installation (Development Mode)

### Prerequisites
- Python 3.10.x
- Windows OS

### Setup

```bash
git clone https://github.com/your-username/AI-Sentiment-Analyzer-PyQt.git
cd AI-Sentiment-Analyzer-PyQt
pip install -r requirements.txt
python app.py
