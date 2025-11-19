from adk.agent import Agent, AgentRouter, Tool
from adk.memory import InMemorySessionService
from adk.llm import GeminiLLM
import logging

# Observability setup
logging.basicConfig(filename='agent.log', level=logging.INFO)

# Tool Example: FAQ Search
class FAQTool(Tool):
    def search(self, query):
        faq_db = {
            "vacation": "Company vacation policy is ...",
            "password reset": "You can reset your password via ..."
        }
        return faq_db.get(query.lower(), "No FAQ found for your query.")

# Sub-agent: HR
class HRSupportAgent(Agent):
    def __init__(self):
        self.llm = GeminiLLM()
        self.tool = FAQTool()
    def run(self, input, session):
        answer = self.tool.search(input)
        response = self.llm.ask(f"{input} Context: {answer}")
        session.save_memory('last_hr_query', input)
        logging.info(f"HR Agent handled: {input}")
        return response

# Sub-agent: IT
class ITSupportAgent(Agent):
    def __init__(self):
        self.llm = GeminiLLM()
        self.tool = FAQTool()
    def run(self, input, session):
        answer = self.tool.search(input)
        response = self.llm.ask(f"{input} Context: {answer}")
        session.save_memory('last_it_query', input)
        logging.info(f"IT Agent handled: {input}")
        return response

# Sub-agent: Customer Service
class CustomerServiceAgent(Agent):
    def __init__(self):
        self.llm = GeminiLLM()
    def run(self, input, session):
        response = self.llm.ask(input)
        session.save_memory('last_cs_query', input)
        logging.info(f"CS Agent handled: {input}")
        return response

# Master Router Agent
class SupportBotRouter(AgentRouter):
    def __init__(self):
        self.hr = HRSupportAgent()
        self.it = ITSupportAgent()
        self.cs = CustomerServiceAgent()
        self.memory_service = InMemorySessionService()
    def route(self, user_id, input):
        session = self.memory_service.get_session(user_id)
        if "HR" in input:
            return self.hr.run(input, session)
        elif "IT" in input or "password" in input:
            return self.it.run(input, session)
        else:
            return self.cs.run(input, session)

# Entrypoint example
if __name__ == "__main__":
    router = SupportBotRouter()
    user_id = "user_001"
    query = "How do I reset my password?"
    print(router.route(user_id, query))
