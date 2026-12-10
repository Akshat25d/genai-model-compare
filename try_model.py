from langchain_core.messages import SystemMessage, HumanMessage
from models import build_chat_model

model = build_chat_model("mistral")
messages = [
    SystemMessage(content="Explain like I'm 10."),
    HumanMessage(content="What is RAG?"),
]
response = model.invoke(messages)

print(type(response).__name__)
print(response.content)