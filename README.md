# GenAI Model Compare

Send one prompt to Llama 3.2, IBM Granite and Mistral, and compare
their answers side by side. Everything runs locally with Ollama.

## Features
- Beginner, intermediate and expert answer levels
- Structured JSON output, validated with Pydantic
- Response time and status for each model
- A failure in one model does not stop the others

## Tech stack
Python, Flask, Jinja, LangChain, Ollama

## Run it
1. Install Ollama, then pull the models:
   ```
   ollama pull llama3.2:3b
   ollama pull granite3.3:2b
   ollama pull mistral:7b
   ```
2. Create and activate a virtual environment.
3. `pip install -r requirements.txt`
4. `python app.py` and open http://127.0.0.1:5000

## Limitations
- Small local models can give confident but wrong answers.
- Timings include model loading and depend on your hardware.

## What I learned
I learned how different models can produce different outputs for a same prompt.