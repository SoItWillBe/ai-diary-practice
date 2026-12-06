from config import OPENAI_MODEL
from pathlib import Path
from langchain_core.messages import BaseMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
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


def run_openai(prompt, api_key):
    llm = ChatOpenAI(model=OPENAI_MODEL,
        stream_usage = True,
        api_key=api_key,
        timeout=60,
        max_retries=2
    )
    llm = llm.with_structured_output(schemas.OutputMessage)
    return llm.invoke(prompt)
