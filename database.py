
import chromadb
import hashlib

from chromadb.utils.embedding_functions import (
    SentenceTransformerEmbeddingFunction
)


# Embedding model
embedding_function = SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)


# Create persistent database
client = chromadb.PersistentClient(
    path="./chroma_db"
)


# Create collection
collection = client.get_or_create_collection(
    name="recipe_collection",
    embedding_function=embedding_function,
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks, filename):

    ids = []
    documents = []
    metadatas = []

    for index, chunk in enumerate(chunks):

        unique_text = (
            filename
            + str(chunk["page"])
            + str(index)
            + chunk["text"]
        )

        document_id = hashlib.sha256(
            unique_text.encode("utf-8")
        ).hexdigest()

        ids.append(document_id)
        documents.append(chunk["text"])

        metadatas.append({
            "source": filename,
            "page": chunk["page"]
        })

    if documents:
        collection.upsert(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )


def retrieve_chunks(question, top_k=4):

    if collection.count() == 0:
        return []

    results = collection.query(
        query_texts=[question],
        n_results=min(top_k, collection.count())
    )

    retrieved = []

    for document, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):

        retrieved.append({
            "text": document,
            "source": metadata["source"],
            "page": metadata["page"],
            "distance": distance
        })

    return retrieved
