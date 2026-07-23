from typing import Any


class SimpleReranker:
    def score(self, query: str, text: str) -> float:
        """
        Very simple example relevance score.
        Counts how many query words appear in the document text.
        """
        query_words = query.lower().split()
        document_text = text.lower()

        return float(
            sum(1 for word in query_words if word in document_text)
        )

def filter_out_disallowed_documents(
    documents: list[dict[str, Any]],
    user_roles: set[str],
):
    filtered_documents = []
    for document in documents:
        if set(document["allowed_roles"]) & user_roles:
            filtered_documents.append(document)

    return filtered_documents


def rerank_documents(
    query: str,
    documents: list[dict[str, Any]],
    user_roles: set[str],
    limit: int = 5,
    batch_size: int = 10,
) -> list[dict[str, Any]]:
    if len(documents == 0):
        raise ValueError("There are 0 documents in the documents list, no objects to rerank")
    
    reranker = SimpleReranker()
    scored_documents = []

    for batch_start in range(0, len(documents), batch_size):
        current_document_batch = documents[batch_start: batch_start + batch_size]

        # another function does the filtering out
        allowed_documents = filter_out_disallowed_documents(
            documents=current_document_batch,
            user_roles=user_roles
        )

        # this goes after taking out the documents with the non allowed roles
        # because otherwise we are processing the document without actually having the required permissions
        non_empty_documents = []
        for document in allowed_documents:
            if len(document.keys()) > 0:
                non_empty_documents.append(document)

        # scoring happens here, after filtering out the disallowed docs and taking out the empty docs
        for document in non_empty_documents:
            score = reranker.score(query, document["text"])

            document["score"] = score
            scored_documents.append(document)

    scored_documents.sort(
        key=lambda document: document["score"],
        reverse=True,
    )

    return scored_documents[:limit]
