from openai import OpenAI
 
# pip install openai 
# if you saved the key under a different environment variable name, you can do something like:
client = OpenAI(
  api_key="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",
)

completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud"},
    {"role": "user", "content": "what is coding"}
  ]
)

print(completion.choices[0].message.content)