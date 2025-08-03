from crewai import Agent
from langchain_community.chat_models import ChatOpenAI

def make_checker() -> Agent:
    llm = ChatOpenAI(temperature=0)

    def yes_no(statement: str) -> bool:
        prompt = (
            "Answer YES or NO only. Is the following passage factually "
            "supported by its cited sources?\n\n" + statement
        )
        resp = llm.invoke(prompt).content.strip().upper()
        return resp.startswith("YES")

    return Agent(
        name="FactChecker",
        role="Verifies factual consistency",
        tools=[yes_no],          # register the helper as a Tool automatically
        memory=True,
    )
