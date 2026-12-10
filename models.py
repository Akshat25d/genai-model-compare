from langchain_ollama import ChatOllama
from config import MODELS, DEFAULT_TEMPERATURE


def build_chat_model(model_key, temperature=DEFAULT_TEMPERATURE, output_format=None):
    settings = MODELS[model_key]
    if settings["provider"] != "ollama":
        raise ValueError(f"Unknown provider: {settings['provider']}")
    return ChatOllama(model=settings["model_name"], temperature=temperature,
                      format=output_format)