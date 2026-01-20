import openai
import os
from dotenv import load_dotenv, find_dotenv

# Cargar clave desde .env
_ = load_dotenv(find_dotenv())
openai.api_key = os.getenv("OPENAI_API_KEY")

# Prompt básico
prompt = "Explica en 3 puntos por qué el aprendizaje automático es importante."

try:
    response = openai.chat.completions.create(
        model="gpt-4o-mini",  # Podés usar gpt-4o-mini o gpt-4.1
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200
    )
    print("Respuesta del modelo:\n")
    print(response.choices[0].message.content)
except Exception as e:
    print("Error:", str(e))
