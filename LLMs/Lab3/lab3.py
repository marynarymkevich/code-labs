from pathlib import Path
import ollama
import json
from typing import Literal
from pydantic import BaseModel, Field

MODEL = "llama3.2"
DATA = Path(__file__).parent 
def ask(prompt, system=None, temperature=0.7):
    """Send one prompt to the model and return the answer as text."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    response = ollama.chat(model=MODEL, messages=messages, options={"temperature": temperature})
    return response.message.content


# Exercise 1
def summarise(text):
    prompt = f"Summarise this customer message in one sentence:\n\n{text}"
    return ask(prompt, temperature=0)


raw_text = (DATA / "customer_messages.txt").read_text(encoding="utf-8")
messages = raw_text.strip().split("---")

for i, msg in enumerate(messages, start=1):
    print(f"Message {i}: {summarise(msg)}")


# Exercise 2
first_message = messages[0].strip()
prompt_ex2 = (
    "Extract the customer's name, the bike type, and the problem from this message as JSON.\n\n"
    f"{first_message}"
)

response = ollama.chat(
    model=MODEL,
    messages=[{"role": "user", "content": prompt_ex2}],
    format="json",
    options={"temperature": 0},
)

data = json.loads(response.message.content)
print(data)


from typing import Literal
from pydantic import BaseModel, Field


# Exercise 3
class Ticket(BaseModel):
    category: Literal["booking", "repair", "complaint", "damage", "other"]
    urgency: int = Field(ge=1, le=5)
    customer_name: str | None
    summary: str


tickets = []
for i, msg in enumerate(messages, start=1):
    prompt_ex3 = f"Extract a support ticket from this customer message:\n\n{msg}"
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt_ex3}],
        format=Ticket.model_json_schema(),
        options={"temperature": 0},
    )
    ticket = Ticket.model_validate_json(response.message.content)
    tickets.append(ticket)
    print(f"Ticket {i}: {ticket}")

# Format is fine, all 8 tickets match the schema.
# Content is bad though, urgency is 2 for everything (even Laura and Kevin),
# and categories are wrong (Kevin -> booking, Ahmed -> complaint).
# Max's prompt injection also got through.