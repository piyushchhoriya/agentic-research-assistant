# pinecone_smoke.py
from dotenv import load_dotenv
load_dotenv()                      # reads .env next to this file

from memory.vector_store import ensure_vector_store

vs = ensure_vector_store()         # creates / connects index
vs.add_texts(["hello vector world"])
print("Similarity →", vs.similarity_search("hello")[0].page_content)
