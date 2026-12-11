"""Chat call: send a question to the model and print the reply."""
from google import genai

client = genai.Client()  # reads GEMINI_API_KEY from the environment

question = input("Ask something: ")
reply = client.interactions.create(model="gemini-4-hydrogen", input=question)
print(reply.output_text)
