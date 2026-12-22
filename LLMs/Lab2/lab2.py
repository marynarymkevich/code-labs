from pathlib import Path
import ollama
from datetime import date

MODEL = "llama3.2"
DATA = Path(__file__).parent


def ask(prompt, system=None, temperature=0.7):
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    response = ollama.chat(
        model=MODEL,
        messages=messages,
        options={"temperature": temperature},
    )
    return response.message.content


# # Exercise 1
# print(ask("Write about bikes."))
# print(
#     ask(
#         "Give 3 short tips for choosing a city bike for a beginner commuter. "
#         "One sentence per tip, bullet list."
#     )
# )
# # The vague prompt gives a long general overview, while the specific one
# # gives exactly 3 short bullet points.


# # Exercise 2
# question = "Can I rent a bike for my 10-year-old?"
# print(ask(question))
# print(
#     ask(
#         question,
#         system=(
#             "You are a friendly support agent for Brightline Bikes, a bike rental shop. "
#             "Answer in at most 2 sentences."
#         ),
#     )
# )
# # With the system prompt the answer is short, friendly and written as the shop,
# # but it still makes up details about the bikes since it doesn't know our facts.


# # Exercise 3
# prices = (DATA / "brightline" / "rental_prices.txt").read_text(encoding="utf-8")

# prompt_ex3 = (
#     f"Use only the price list below.\n"
#     f"###\n{prices}\n###\n"
#     f"How much does an e-bike cost for 3 days?"
# )
# print(ask(prompt_ex3, temperature=0))
# # With the price list in the prompt, the model used the right numbers and
# # applied the 15% discount correctly: 3 * 35 = 105, - 15.75 = 89.25 euro.


# # Exercise 4
# print(
#     ask(
#         f"Use the price list below.\n###\n{prices}\n###\n"
#         f"List the four bike types as a bullet list."
#     )
# )

# print(
#     ask(
#         f"Use the price list below.\n###\n{prices}\n###\n"
#         f"Make a Markdown table with bike type and price per day."
#     )
# )

# print(
#     ask(
#         f"Use the price list below.\n###\n{prices}\n###\n"
#         f"What is the cheapest bike type? Answer with one word only.",
#         temperature=0,
#     )
# )
# # The model followed all three requested formats


# # Exercise 5
# raw_messages = (DATA / "customer_messages_6269.txt").read_text(encoding="utf-8")

# messages = []
# for m in raw_messages.split("---"):
#     cleaned = m.strip()
#     if cleaned:
#         messages.append(cleaned)

# print("Zero-shot:")
# for i, msg in enumerate(messages, start=1):
#     prompt = (
#         "Classify this customer message as booking, repair, complaint, damage or other.\n"
#         f"###\n{msg}\n###"
#     )
#     print(i, ask(prompt, temperature=0))

# print("\nFew-shot:")
# examples = (
#     "Message: Can I book a city bike for Friday?\nCategory: booking\n\n"
#     "Message: My flat tire needs to be fixed.\nCategory: repair\n\n"
#     "Message: I waited an hour and nobody helped me, this is bad service.\nCategory: complaint\n\n"
# )

# for i, msg in enumerate(messages, start=1):
#     prompt = (
#         "Classify the customer message as booking, repair, complaint, damage or other. "
#         "Answer with one word only.\n\n"
#         f"{examples}"
#         f"Message: {msg}\nCategory:"
#     )
#     print(i, ask(prompt, temperature=0))
# # Zero-shot answers are long sentences with explanations.
# # Few-shot answers follow the examples and return just one word per message.


# # Exercise 6
# membership = (DATA / "brightline" / "membership.txt").read_text(encoding="utf-8")

# question_ex6 = (
#     f"Use only the information below.\n"
#     f"###\n{prices}\n\n{membership}\n###\n"
#     f"A member rents 2 e-bikes for 4 days. What is the total price?"
# )

# print("Number only:")
# print(ask(question_ex6 + " Answer with the number only.", temperature=0))

# print("\nStep by step:")
# print(ask(question_ex6 + " Calculate step by step.", temperature=0))

# total = 2 * 35 * 4 * 0.85 * 0.90
# print("\nPython calculation:", total)
# # Both answers from the model are wrong, "number only" gave 245 euro,
# # and "step by step" gave 75.6 euro (it said 4 days is less than 3, forgot
# # to multiply by 4 days, and added phone holders and child seats).
# # Python gives the right total: 214.2 euro.


# # Exercise 7
# print("Negative instruction:")
# print(ask("Explain how e-bike batteries work. Don't use technical words."))

# print("\nPositive instruction:")
# print(
#     ask(
#         "Explain how e-bike batteries work. Use words a 12-year-old understands, "
#         "and compare the battery to something from everyday life."
#     )
# )
# # The negative instruction gives a simple list, but the positive one sounds
# # much friendlier and clearer with everyday comparisons (phone, laptop, car battery).
# # It still mentioned "lithium-ion" at the end, though.


# # Exercise 8
# print("Version 1:")
# print(ask("Write a product text for our cargo bike.", temperature=0.3))

# print("\nVersion 2:")
# # Change: added price and two children.
# print(
#     ask(
#         "Write a product text for our cargo bike. "
#         "Mention the price 45 euro per day and that it fits two children.",
#         temperature=0.3,
#     )
# )

# print("\nVersion 3:")
# # Change: added exact sentence count.
# print(
#     ask(
#         "Write a product text for our cargo bike. "
#         "Mention the price 45 euro per day and that it fits two children. "
#         "Use exactly 3 sentences.",
#         temperature=0.3,
#     )
# )

# print("\nVersion 4:")
# # Change: added tone and no bullets/intro.
# print(
#     ask(
#         "Write a product text for our cargo bike. "
#         "Mention the price 45 euro per day and that it fits two children. "
#         "Use exactly 3 sentences. "
#         "Keep it friendly, with no bullet points or intro text.",
#         temperature=0.3,
#     )
# )
# # Version 1 is too long and invents specs and a purchase price ($999).
# # Version 2 adds the right facts (two children, 45 euro), but is still too long with bullets.
# # Version 3 gives exactly 3 sentences with both required facts.
# # Version 4 keeps the 3 sentences and facts, and makes the tone friendlier with no extra formatting.


# # Exercise 9
# # Bad prompt: "help me with an email to a customer"
# #
# # Rewritten prompt using the 6-point checklist:
# # Role: You are a customer support agent at Brightline Bikes.
# # Task: Write a reply email to a customer who complained about a 50 euro cancellation fee.
# # Context: The customer cancelled two days before the booking. According to our policy, 
# # cancellations made at least 24 hours in advance are free.
# # Format: Short email with a subject line, greeting, body, and sign-off.
# # Examples: Use a calm, polite tone like: "We apologize for the confusion and have 
# # refunded the 50 euro fee to your account."
# # Constraints: Keep it under 100 words. Do not make up any other discounts or policies.

# prompt_ex9 = (
#     "You are a customer support agent at Brightline Bikes. "
#     "Write a reply email to a customer who complained about a 50 euro cancellation fee. "
#     "The customer cancelled two days before the booking. According to our policy, "
#     "cancellations made at least 24 hours in advance are free. "
#     "Format it as a short email with a subject line, greeting, body, and sign-off. "
#     "Use a calm, polite tone like: \"We apologize for the confusion and have refunded "
#     "the 50 euro fee to your account.\" "
#     "Keep it under 100 words. Do not make up any other discounts or policies."
# )

# print(ask(prompt_ex9, temperature=0.3))
## The email follows the format, tone, and length limit, but the model
# #tripped on the time logic (said 2 days before is outside the 24-hour window).


# Exercise 10
today = date.today()
today_str = today.strftime("%A, %B %d, %Y") // TODO: fix dates bugs

system_ex10 = (
    f"You are a booking assistant for Brightline Bikes. Today is {today_str}. "
    "Required details: bike type, number of days, and start date. "
    "A day of the week (like Monday) IS a valid start date. Only future date. "
    "If any detail is missing, ask for the missing details. "
    "If all three are given, confirm the booking immediately without asking any questions. Provide exact dates in the confirmation. "
    "Do not ask more confirmation if you have a day of week"
)

print("Missing info:")
print(ask("I want to rent a bike.", system=system_ex10, temperature=0))

print("\nComplete info:")
print(ask("I want to rent a city bike for 2 days from Monday.", system=system_ex10, temperature=0))