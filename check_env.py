from dotenv import load_dotenv
load_dotenv()                    # read .env

import os
for k in ("OPENAI_API_KEY",
          "TAVILY_API_KEY",
          "PINECONE_API_KEY",
          "PINECONE_ENVIRONMENT"):
    print(f"{k:20}", "→",
          os.getenv(k)[:8] + "…" if os.getenv(k) else "❌  NOT SET")
