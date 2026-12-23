import ollama
import time

MODEL = "llama3.2"

# Exercise 2
response = ollama.chat(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": "Explain what a large language model is in two sentences.",
        }
    ],
)

text = response.message.content
print(text)


# Exercise 3
prompt_tokens = response.prompt_eval_count
answer_tokens = response.eval_count
words = len(text.split())

print("Prompt tokens:", prompt_tokens)
print("Answer tokens:", answer_tokens)
print("Words:", words)
print("Tokens per word:", round(answer_tokens / words, 2))


# Exercise 4
def ask(prompt, temperature=0.7): 
    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        options={"temperature": temperature},
    )
    return response.message.content

print(ask("Say hello in three languages."))


# Exercise 5
prompt = "Suggest one name for a new bike shop. Answer with the name only."

print("\nTemperature 0:")
for i in range(3):
    print(ask(prompt, temperature=0))

print("\nTemperature 1.5:")
for i in range(3):
    print(ask(prompt, temperature=1.5))

# At temperature 0 the model gives the same name every time.
# At temperature 1.5 the names are different and much more random.


# Exercise 6
print(ask("My name is Alex."))
print(ask("What is my name?"))

# The model doesn't know my name because each call is separate
# and it doesn't remember previous messages.


# Exercise 7
print(ask("What is the newest version of Python you know about?"))
print(ask("What happened in the news yesterday?"))

# The model says its knowledge cutoff is December 2023 and names Python 3.11.0
# as the latest version. It can't know
# yesterday's news because it only knows data up to its training cutoff date.


# Exercise 8
for i in range(3):
    print(ask("How many times does the letter r appear in the word strawberry?"))

print("Python count:", "strawberry".count("r"))

# Python correctly gives 3, while the model said 2 all three times.
# Small models often get this wrong because they see tokens (pieces of words),
# not individual letters.


# Exercise 9
# Basically, a chatbot doesn't understand text the way we do.
# It splits everything into small parts called tokens, and after its training
# on a lot of text from the internet and books, it learns which parts usually
# go together. When it replies, it just predicts the next token over and over
# until the sentence is finished. The temperature decides how random those
# choices are: low gives more normal, predictable answers, and high makes
# them more varied and sometimes a bit weird.


# Exercise 10 (challenge)
questions = [
    "Explain what a database index is in two sentences.",
    "How many times does the letter r appear in the word strawberry?",
    "Give three tips for learning Python.",
]

for model_name in ["llama3.2", "llama3.2:1b"]:
    print(f"\n=== Model: {model_name} ===")
    for q in questions:
        start = time.perf_counter()
        response = ollama.chat(
            model=model_name,
            messages=[{"role": "user", "content": q}],
        )
        elapsed = time.perf_counter() - start
        print(f"\nQ: {q}")
        print(f"Time: {elapsed:.2f}s")
        print(f"A: {response.message.content}")

# llama3.2:1b is faster (0.44s vs 0.71s on strawberry, 6.80s vs 10.30s on Python tips).
# Both got the strawberry question wrong (said 2 instead of 3).
# llama3.2 gave slightly better answers on the Python tips; 1b invented a fake site called "PicoTrends".