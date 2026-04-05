import os
import json
import pdfplumber
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += (page.extract_text() or "") + "\n"
    return text

def process_with_llm(text):
    # versión sin costo (puedes usar esta por ahora)
    return {
        "cliente": "Demo",
        "monto": 100000,
        "fecha": "2024-01-01",
        "nivel_riesgo": "medio",
        "resumen": "Simulación sin API"
    }

def process_folder(folder):
    results = []

    for file in os.listdir(folder):
        if file.endswith(".pdf"):
            path = os.path.join(folder, file)
            text = extract_text_from_pdf(path)
            data = process_with_llm(text)
            data["archivo"] = file
            results.append(data)

    return results