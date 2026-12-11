"""Structured output: turn a free-text trade order into validated JSON."""
from google import genai
from pydantic import BaseModel


class Order(BaseModel):
    product: str
    quantity_kg: float
    destination: str
    deadline: str


client = genai.Client()

reply = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Ship 200 kg turmeric to Dubai by Friday.",
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": Order.model_json_schema(),
    },
)

order = Order.model_validate_json(reply.output_text)
print(order.model_dump_json(indent=2))
