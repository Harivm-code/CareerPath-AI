# CareerPath AI - Python 3.14 / VS Code

This version replaces the uploaded Google Colab + Gemini implementation with
a local Ollama chatbot. It does not require a Gemini API key or Google Colab.

## Requirements
- Python 3.14
- Ollama for Windows
- Model: `llama3.2`
- Internet for installing packages and gTTS voice generation
- Chrome or Edge recommended for browser speech recognition

## Setup in VS Code (PowerShell)

Open this folder in VS Code, then run:

```powershell
py -3.14 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If you already have a working Python 3.14 virtual environment, activate it
instead of creating another one.

## Start Ollama

Make sure Ollama is installed and running. In a terminal:

```powershell
ollama list
```

If `llama3.2` is not listed:

```powershell
ollama pull llama3.2
```

## Run the website

```powershell
python app.py
```

Open this address in your browser:

http://127.0.0.1:7860

Press Ctrl+C in the terminal to stop the server.

## Voice features
- Voice input uses the browser's Web Speech Recognition API (Chrome/Edge).
  Choose English or Kannada before recording. Browser/language support varies.
- Voice output uses gTTS. It requires internet, but no API key.
- The chat itself uses Ollama locally.

## Windows Application Control note
This project intentionally uses Flask rather than Gradio, and does not directly
depend on pandas or orjson. If Windows Application Control blocks a Python
package's DLL or native extension, reinstalling it may not resolve the policy
block. Do not disable Windows security; check CodeIntegrity logs or ask the
device administrator to approve the package.
