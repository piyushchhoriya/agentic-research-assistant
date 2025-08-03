from crewai import Agent
from agents.web_searcher import make_search_agent
from agents.summarizer   import make_summarizer
from agents.fact_checker import make_checker
from rl.self_critique    import reward

class Controller:
    def __init__(self):
        self.searcher  = make_search_agent()
        self.summarizer= make_summarizer()
        self.checker   = make_checker()

    def handle_query(self, question: str) -> str:
        try:
            sources = self.searcher.invoke(question)  # returns list of URLs/text
            summary = self.summarizer.invoke(sources)
            ok      = self.checker.invoke(summary)

            reward(ok)         # RL feedback loop

            if ok:
                return summary
            return "⚠️ I could not fully verify the result."
        except Exception as e:
            return f"❌ Error: {e}"

def make_controller() -> Controller:
    return Controller()
