from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = []
index = faiss.IndexFlatL2(384)

def add_document(text):
    try:
        vec = model.encode([text])
        index.add(np.array(vec))
        documents.append(text)
    except Exception as e:
        print(f"Error adding document: {e}")


def search_docs(query):
    try:
        # If no documents
        if len(documents) == 0:
            return []

        # Step 1: Semantic search (FAISS)
        vec = model.encode([query])
        D, I = index.search(np.array(vec), k=3)

        results = [documents[i] for i in I[0] if i < len(documents)]

        # Step 2: Fallback keyword search (if FAISS fails)
        if not results:
            keyword_results = []

            for doc in documents:
                if query.lower() in doc.lower():
                    keyword_results.append(doc)

            if keyword_results:
                return keyword_results[:5]

            # Step 3: Final fallback
            return documents[:5]

        return results

    except Exception as e:
        return [f"Error: {str(e)}"]




#def search_docs(query):
#     if len(documents) == 0:
#         return []
#     vec = model.encode([query])
#     D, I = index.search(np.array(vec), k=3)
#     return [documents[i] for i in I[0]]