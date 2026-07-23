

if __name__ == "__main__":
    from reranker import rerank_documents
    import example_data

    reranked_docs = rerank_documents(
        query="vacation", 
        documents=example_data.DOCUMENTS,
        user_roles={"hr"}
    )
    for doc in reranked_docs:
        print(doc)