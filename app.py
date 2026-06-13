import re
import os
from flask import Flask, render_template, request, jsonify
import openai
import pandas as pd
# For language detection
from langdetect import detect, DetectorFactory

# LangChain and FAISS imports
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.docstore.document import Document

# Ensure deterministic language detection
DetectorFactory.seed = 0

# Inline API key (not recommended for production)
REDACTED_SECRET_ASSIGNMENT =REDACTED_SECRET
openai.api_key =REDACTED_SECRET

app = Flask(__name__)

# Load and normalize CSV
df = pd.read_csv("data.csv")
df = df.rename(columns={"Categoría coloquial (PR)": "CategoriaPR"})
df.columns = df.columns.str.strip()
for col in df.select_dtypes(include="object"):
    df[col] = df[col].str.strip()

# Build Documents for vector store
docs = []
for idx, row in df.iterrows():
    txt = (f"Pasillo: {row.Pasillo} | "
           f"Categoría: {row.Categoría} | "
           f"Coloquial: {row.CategoriaPR} | "
           f"Marca: {row.Marca} | "
           f"Área góndola: {row['Área en la góndola']} | "
           f"Ubicación frontal: {row['Ubicación según entrada principal']} | "
           f"Ubicación trasera: {row['Ubicación según entrada trasera']}")
    docs.append(Document(page_content=txt, metadata={"row": idx}))

# Create embeddings and index
embeddings = OpenAIEmbeddings(openai_api_key=REDACTED_SECRET
vector_store = FAISS.from_documents(docs, embeddings)


def retrieve_context(query: str, k: int = 5):
    """Retrieve the top-k most relevant documents for the query."""
    return vector_store.similarity_search(query, k=k)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/send_message", methods=["POST"])
def send_message():
    user_message = request.form.get("message", "").strip()
    # Language code sent from client ('en' or 'es')
    lang = request.form.get("language", "en")

    if not user_message:
        return jsonify({"response": ""})

    # Special command: Shop Online / Shopper Online
    if user_message.lower() in ["shop online", "shopper online"]:
        entries = []
        for _, row in df.iterrows():
            if lang == 'es':
                entries.append(
                    f"{row['CategoriaPR']} ({row['Marca']}): Pasillo {row['Pasillo']}, "
                    f"Área góndola {row['Área en la góndola']}, "
                    f"Ubicación frontal {row['Ubicación según entrada principal']}, "
                    f"Ubicación trasera {row['Ubicación según entrada trasera']}"
                )
            else:
                entries.append(
                    f"{row['CategoriaPR']} ({row['Marca']}): Aisle {row['Pasillo']}, "
                    f"Gondola area {row['Área en la góndola']}, "
                    f"Front location {row['Ubicación según entrada principal']}, "
                    f"Back location {row['Ubicación según entrada trasera']}")
        full_list = "\n".join(entries)
        return jsonify({"response": full_list})

    # For other queries, perform similarity search
    try:
        # Detect language if needed for AI prompt, fallback to client lang
        detected = detect(user_message)
    except Exception:
        detected = lang

    # Retrieve context snippets
    results = retrieve_context(user_message, k=5)
    context_block = "\n\n".join([r.page_content for r in results])

    # Build system prompt based on detected language
    if detected == 'es' or lang == 'es':
        system_prompt = (
            "Eres Capri Assistant. Usa los siguientes datos del plano de la tienda para responder a la pregunta del usuario. "
            "Si el usuario pregunta en español, responde en español. Sé conciso y utiliza el mismo idioma.\n\n"
            f"{context_block}")
    else:
        system_prompt = (
            "You are Capri Assistant. Use the following store-layout data to answer the user's question. "
            "If the user writes in English, respond in English. Be concise and use the same language the user used.\n\n"
            f"{context_block}")

    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_message
        },
    ]

    try:
        resp = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            temperature=0.7,
            max_tokens=REDACTED_SECRET
        )
        bot_response = resp.choices[0].message.content.strip()
    except Exception as e:
        bot_response = f"Error contacting OpenAI: {e}"

    return jsonify({"response": bot_response})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
