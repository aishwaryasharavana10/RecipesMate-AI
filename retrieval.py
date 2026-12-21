
from database import retrieve_chunks


def get_relevant_context(question):

    results = retrieve_chunks(question, top_k=4)

    if not results:
        return []

    relevant_results = [
        item for item in results
        if item["distance"] <= 0.75
    ]

    return relevant_results

