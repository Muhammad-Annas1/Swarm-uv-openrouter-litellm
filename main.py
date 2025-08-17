# ---- LITELLM IMPORT ----
from litellm import completion  # LiteLLM function for sending prompts
import os

# ---- OPENROUTER API KEY ----
# OpenRouter key environment se le rahe hain
api_key = os.getenv("OPENROUTER_API_KEY")

# ---- PROMPT & MODEL (OPENROUTER) ----
# model="openrouter/..." ka matlab hai request OpenRouter ke through jayegi
# OpenRouter backend pe hum koi bhi supported LLM choose kar sakte hain
response = completion(
    model="openrouter/openai/gpt-4o-mini",  # OpenRouter → OpenAI GPT-4o Mini
    messages=[
        {"role": "system", "content": "You are a poetic assistant."},
        {"role": "user", "content": "Write a 2 line poem about the moon."}
    ],
    api_key=api_key  # LiteLLM ko key dete hain (OpenRouter ki)
)

# ---- OUTPUT ----
print("Model response:", response['choices'][0]['message']['content'])
