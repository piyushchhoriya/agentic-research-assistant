from crewai import Agent
from langchain.chains.summarize import load_summarize_chain
from langchain_community.chat_models import ChatOpenAI

def make_summarizer() -> Agent:
    llm = ChatOpenAI(temperature=0.3, model="gpt-4o-mini")
    chain = load_summarize_chain(llm, chain_type="refine")

    # wrap the chain inside an Agent-compatible callable
    def summarize(docs: list[str]) -> str:
        return chain.run(docs)

    return Agent(
        name="Summarizer",
        role="Synthesises multi-doc input into concise Markdown bullets",
        tools=[summarize],
        memory=True,
    )
