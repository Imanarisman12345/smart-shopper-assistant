from flask import Flask, request, jsonify, render_template
from haystack.document_stores import InMemoryDocumentStore
from haystack.nodes import BM25Retriever
from haystack.pipelines import DocumentSearchPipeline
from haystack.schema import Document
import json

# ----------------------------
# STEP 1: Load data dari JSON
# ----------------------------
with open("common_info.json", "r") as file:
    raw_data = json.load(file)

documents = []
for item in raw_data:
    question = item.get("question", "").strip()
    answer = item.get("answer", "").strip()
    if question and answer:
        documents.append(Document(content=answer, meta={"question": question}))

# ------------------------------------------
# STEP 2: Setup Haystack pipeline BM25
# ------------------------------------------
document_store = InMemoryDocumentStore(use_bm25=True)
document_store.write_documents(documents)

retriever = BM25Retriever(document_store=document_store)
pipeline = DocumentSearchPipeline(retriever)

# ----------------------------
# STEP 3: Flask app
# ----------------------------
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_question = request.json.get("question")
    result = pipeline.run(query=user_question, params={"Retriever": {"top_k": 1}})
    answer = result["documents"][0].content if result["documents"] else "Maaf, jawaban tidak ditemukan."
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True, port=5001)
