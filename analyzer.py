from config import OPENAI_MODEL, OPENAI_API_KEY
from pathlib import Path
from langchain_core.messages import BaseMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langsmith import traceable
import schemas


def prepare_prompt(path_to_instruction, user_prompt) -> list[BaseMessage]:
    path = Path(path_to_instruction)
    instruction = path.read_text(encoding="utf-8")
    template = ChatPromptTemplate.from_messages([
        ("system", "{instruction}"),
        ("user", "{user_prompt}"),
    ])
    return template.format_messages(
        instruction=instruction,
        user_prompt=user_prompt
    )

def run_openai(prompt):
    llm = ChatOpenAI(model=OPENAI_MODEL,
        stream_usage = True,
        api_key=OPENAI_API_KEY,
        timeout=60,
        max_retries=2,
        reasoning_effort="low"
    )
    llm = llm.with_structured_output(schemas.OutputMessage)
    return llm.invoke(prompt)
