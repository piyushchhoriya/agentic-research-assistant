# import os, pinecone
# from langchain.vectorstores import Pinecone
# from langchain.embeddings import OpenAIEmbeddings

# _INDEX = "agentic-memory"

# def ensure_vector_store():
#     pinecone.init(api_key=os.getenv("PINECONE_API_KEY"), environment="gcp-starter")
#     if _INDEX not in pinecone.list_indexes():
#         pinecone.create_index(_INDEX, dimension=1536, metric="cosine")
#     return Pinecone(_INDEX, OpenAIEmbeddings().embed_query, "text")

import os
from langchain_community.vectorstores import Pinecone as LCPinecone
from langchain_community.embeddings import OpenAIEmbeddings
from pinecone import Pinecone, ServerlessSpec


# ---------- configure once ----------
_INDEX_NAME       = "agentic-memory"
_EMBED_DIM        = 1536          # OpenAI text-embedding-3-small
_PINECONE_CLOUD   = "gcp"         # or "gcp"
_PINECONE_REGION  = "us-central1"   # pick any available region
# ------------------------------------


def _pc_client() -> Pinecone:
    """Return a singleton Pinecone client."""
    api_key = os.getenv("PINECONE_API_KEY")
    if not api_key:
        raise RuntimeError("PINECONE_API_KEY is missing in environment")
    return Pinecone(api_key=api_key)


def ensure_vector_store():
    """
    Create (if needed) and return a LangChain Pinecone vector store
    bound to the `_INDEX_NAME` index.
    """
    pc = _pc_client()

    # create the serverless index once
    if _INDEX_NAME not in pc.list_indexes().names():
        pc.create_index(
            name=_INDEX_NAME,
            dimension=_EMBED_DIM,
            metric="cosine",
            spec=ServerlessSpec(
                cloud=_PINECONE_CLOUD,
                region=_PINECONE_REGION,
            ),
        )

    # connect to index object, then wrap in LangChain helper
    index = pc.Index(_INDEX_NAME)
    embeddings = OpenAIEmbeddings()
    return LCPinecone(index, embeddings.embed_query, "text")
