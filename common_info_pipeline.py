from haystack.document_stores import InMemoryDocumentStore
from haystack.nodes import BM25Retriever
from haystack.pipelines import DocumentSearchPipeline
from haystack.schema import Document
import pymongo

# STEP 1: Ambil data dari MongoDB
client = pymongo.MongoClient("mongodb+srv://11Imanarisman:11Imanarisman@cluster0.djgfsd5.mongodb.net/?appName=Cluster0")  
collection = client["common"]["smartshopper.common_info"]


raw_data = list(collection.find())
print("Contoh data:", raw_data[:1])
print(f"✅ Data dari MongoDB: {len(raw_data)} records")

# STEP 2: Convert ke format Haystack Document
documents = []
for item in raw_data:
    question = item.get("question", "").strip()
    answer = item.get("answer", "").strip()
    if question and answer:
        documents.append(Document(content=answer, meta={"question": question}))

# Validasi jumlah dokumen
if not documents:
    raise ValueError("❌ Tidak ada dokumen valid ditemukan di MongoDB.")

# STEP 3: Buat BM25 Document Store
document_store = InMemoryDocumentStore(use_bm25=True)
document_store.write_documents(documents)
print("✅ BM25 DocumentStore berhasil dibuat dan diisi.")

# STEP 4: Buat Retriever dan Pipeline
retriever = BM25Retriever(document_store=document_store)
pipeline = DocumentSearchPipeline(retriever)

# STEP 5: Input dari user dan jalankan pipeline
user_question = input("💬 Masukkan pertanyaan kamu: ")

# STEP 6: Jalankan pencarian
result = pipeline.run(query=user_question, params={"Retriever": {"top_k": 1}})

# STEP 7: Tampilkan hasil
if result["documents"]:
    print("\n✅ Jawaban ditemukan:")
    print(result["documents"][0].content)
else:
    print("\n⚠️ Tidak ditemukan jawaban untuk pertanyaan tersebut.")
