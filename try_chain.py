from chains import prompt, run_model

# 1. See what the template produces, without calling a model
filled = prompt.invoke({"question": "What is RAG?"})
for message in filled.to_messages():
    print(type(message).__name__, "->", message.content)

# 2. Run the full chain on each model
for key in ["llama", "granite", "mistral"]:
    print(f"\n--- {key} ---")
    print(run_model(key, "What is RAG?"))