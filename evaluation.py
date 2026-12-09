import json
from langsmith import Client
from analyzer import prepare_prompt, run_openai
from config import LANGSMITH_API_KEY, LANGSMITH_ENDPOINT
from langsmith.evaluation import evaluate

client = Client(
    api_key=LANGSMITH_API_KEY,
    api_url=LANGSMITH_ENDPOINT
)

dataset_name="ai_diary_v2"

if not client.has_dataset(dataset_name=dataset_name):
    dataset = client.create_dataset(
        dataset_name=dataset_name,
        description="Dataset for evaluating diary entry analysis"
    )
    with open("dataset.json", "r", encoding="utf-8") as file:
        examples = json.load(file)

    client.create_examples(
        dataset_id=dataset.id,
        examples=examples
    )
else:
    dataset = client.read_dataset(dataset_name=dataset_name)


def evidence_correctness(inputs: dict, outputs: dict) -> bool:
    message = inputs["message"]

    for emotion in outputs["emotions"]:
        if not emotion["evidence"]:
            return False

        for evidence in emotion["evidence"]:
            if not evidence.strip() or evidence not in message:
                return False
    return True


def app_to_evaluate(inputs: dict) -> dict:
    user_input = inputs["message"]
    prompt = prepare_prompt("./prompt.md",user_input)
    response = run_openai(prompt)
    return response.model_dump()


def emotion_correctness(
    outputs: dict,
    reference_outputs: dict
) -> bool:
    actual = set()
    for emotion in outputs["emotions"]:
        actual.add(emotion["name"])
    expected = set(reference_outputs["expected_emotions"])
    return actual == expected

result = evaluate(
    app_to_evaluate,
    data=dataset_name,
    evaluators=[evidence_correctness, emotion_correctness],
    experiment_prefix="ai_diary_baseline",
    max_concurrency=1,
    client=client
)