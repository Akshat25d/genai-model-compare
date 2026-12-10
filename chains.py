import time

from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

from config import MODELS
from models import build_chat_model

SYSTEM_PROMPT = (
    "You are a tutor for a Generative AI course. "
    "Interpret terms in the context of AI. If you are unsure, say so. "
    "Explain at a {level} level."
)


class Answer(BaseModel):          # the shape we want back
    answer: str = Field(description="a short explanation")
    key_points: list[str] = Field(description="2 or 3 short points")


parser = JsonOutputParser(pydantic_object=Answer)

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT + "\n{format_instructions}"),
    ("human", "{question}"),
]).partial(format_instructions=parser.get_format_instructions())


def run_model(model_key, question, level):
    model = build_chat_model(model_key, output_format=Answer.model_json_schema())
    chain = prompt | model | parser
    data = chain.invoke({"question": question, "level": level})
    return Answer.model_validate(data).model_dump()   # fails if fields are missing


def compare_models(question, level):
    results = []
    for key, settings in MODELS.items():
        start = time.time()
        try:
            data = run_model(key, question, level)
            result = {"label": settings["label"], "ok": True, "data": data}
        except Exception as error:
            result = {"label": settings["label"], "ok": False, "error": str(error)}
        result["seconds"] = round(time.time() - start, 1)
        results.append(result)
    return results