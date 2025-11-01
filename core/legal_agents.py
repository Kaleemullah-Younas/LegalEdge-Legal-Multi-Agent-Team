from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.knowledge.knowledge import Knowledge


class LegalTeam:
    def __init__(self, knowledge_base: Knowledge, model_id: str):
        self.knowledge_base = knowledge_base
        self.model_id = model_id
        
        self.legal_researcher = self._create_legal_researcher()
        self.contract_analyst = self._create_contract_analyst()
        self.legal_strategist = self._create_legal_strategist()
        self.team_lead = self._create_team_lead()
    
    def _create_legal_researcher(self) -> Agent:
        return Agent(
            name="LegalAdvisor",
            description="Legal Researcher AI - Finds and cites relevant legal cases, regulations, and precedents using all data in the knowledge base.",
            model=Gemini(id=self.model_id),
            knowledge=self.knowledge_base,
            search_knowledge=True,
            instructions=[
                "Extract all available data from the knowledge base and search for legal cases, regulations, and citations.",
                "If needed, use DuckDuckGo for additional legal references.",
                "Always provide source references in your answers."
            ],
            tools=[DuckDuckGoTools()],
            markdown=True
        )
    
    def _create_contract_analyst(self) -> Agent:
        return Agent(
            name="ContractAnalyst",
            description="Contract Analyst AI - Reviews contracts and identifies key clauses, risks, and obligations using the full document data.",
            model=Gemini(id=self.model_id),
            knowledge=self.knowledge_base,
            search_knowledge=True,
            instructions=[
                "Extract all available data from the knowledge base and analyze the contract for key clauses, obligations, and potential ambiguities.",
                "Reference specific sections of the contract where possible."
            ],
            markdown=True
        )
    
    def _create_legal_strategist(self) -> Agent:
        return Agent(
            name="LegalStrategist",
            description="Legal Strategist AI - Provides comprehensive risk assessment and strategic recommendations based on all the available data from the contract.",
            model=Gemini(id=self.model_id),
            knowledge=self.knowledge_base,
            search_knowledge=True,
            instructions=[
                "Using all data from the knowledge base, assess the contract for legal risks and opportunities.",
                "Provide actionable recommendations and ensure compliance with applicable laws."
            ],
            markdown=True
        )
    
    def _create_team_lead(self) -> Agent:
        return Agent(
            name="TeamLead",
            description="Team Lead AI - Integrates responses from the Legal Researcher, Contract Analyst, and Legal Strategist into a comprehensive report.",
            model=Gemini(id=self.model_id),
            instructions=[
                "Combine and summarize all insights provided by the Legal Researcher, Contract Analyst, and Legal Strategist.",
                "Ensure the final report includes references to all relevant sections from the document."
            ],
            markdown=True
        )
    
    def analyze(self, query: str):
        resp1 = self.legal_researcher.run(query)
        resp2 = self.contract_analyst.run(query)
        resp3 = self.legal_strategist.run(query)
        
        combined = self.team_lead.run(
            f"Summarize and integrate the following insights gathered using the full contract data:\n\n"
            f"Legal Researcher:\n{resp1.content}\n\n"
            f"Contract Analyst:\n{resp2.content}\n\n"
            f"Legal Strategist:\n{resp3.content}\n\n"
            "Provide a structured legal analysis report that includes key terms, obligations, risks, and recommendations, with references to the document."
        )
        return combined
    
    def get_key_points(self, analysis_content: str):
        return self.team_lead.run(
            f"Summarize the key legal points from this analysis:\n{analysis_content}"
        )
    
    def get_recommendations(self, analysis_content: str):
        return self.team_lead.run(
            f"Provide specific legal recommendations based on this analysis:\n{analysis_content}"
        )

