"""Master orchestrator agent that coordinates all specialized agents."""
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class AgentType(str, Enum):
    """Types of specialized agents."""
    NLU = "nlu"
    KNOWLEDGE = "knowledge"
    SQL = "sql"
    DESIGN = "design"
    VOICE = "voice"
    TRANSLATION = "translation"
    FEEDBACK = "feedback"
    LLM = "llm"


@dataclass
class AgentResult:
    """Result from an agent operation."""
    success: bool
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    agent_type: Optional[AgentType] = None


class OrchestratorAgent:
    """Master orchestrator that routes requests to appropriate agents."""
    
    def __init__(self):
        """Initialize the orchestrator."""
        self.agents: Dict[AgentType, Any] = {}
        logger.info("Orchestrator agent initialized")
    
    def register_agent(self, agent_type: AgentType, agent: Any):
        """Register a specialized agent."""
        self.agents[agent_type] = agent
        logger.info(f"Registered agent: {agent_type.value}")
    
    async def process_request(
        self,
        message: str,
        context: Optional[Dict[str, Any]] = None,
        language: str = "en"
    ) -> AgentResult:
        """Process a user request and route to appropriate agents."""
        try:
            # Step 1: NLU - Detect intent and entities
            nlu_result = await self._process_nlu(message)
            if not nlu_result.success:
                return nlu_result
            
            intent = nlu_result.data.get("intent")
            entities = nlu_result.data.get("entities", [])
            
            # Step 2: Route based on intent
            if intent == "knowledge_query":
                return await self._process_knowledge_query(message, entities)
            elif intent == "sql_query":
                return await self._process_sql_query(message, entities)
            elif intent == "design_request":
                return await self._process_design_request(message, entities)
            elif intent == "voice_input":
                return await self._process_voice_input(message)
            elif intent == "translation_request":
                target_lang = context.get("target_language", "en") if context else "en"
                return await self._process_translation(message, target_lang)
            else:
                # Default: Use LLM for general response
                return await self._process_llm(message, context)
                
        except Exception as e:
            logger.error(f"Orchestrator error: {e}")
            return AgentResult(
                success=False,
                error=str(e)
            )
    
    async def _process_nlu(self, message: str) -> AgentResult:
        """Process with NLU agent."""
        if AgentType.NLU in self.agents:
            return await self.agents[AgentType.NLU].process(message)
        # Fallback: Basic intent detection
        return AgentResult(
            success=True,
            data={"intent": "general", "entities": []},
            agent_type=AgentType.NLU
        )
    
    async def _process_knowledge_query(
        self,
        message: str,
        entities: List[Dict]
    ) -> AgentResult:
        """Process knowledge query."""
        if AgentType.KNOWLEDGE in self.agents:
            return await self.agents[AgentType.KNOWLEDGE].query(message, entities)
        return AgentResult(
            success=False,
            error="Knowledge agent not registered"
        )
    
    async def _process_sql_query(
        self,
        message: str,
        entities: List[Dict]
    ) -> AgentResult:
        """Process SQL query."""
        if AgentType.SQL in self.agents:
            return await self.agents[AgentType.SQL].execute(message, entities)
        return AgentResult(
            success=False,
            error="SQL agent not registered"
        )
    
    async def _process_design_request(
        self,
        message: str,
        entities: List[Dict]
    ) -> AgentResult:
        """Process design request."""
        if AgentType.DESIGN in self.agents:
            return await self.agents[AgentType.DESIGN].process(message, entities)
        return AgentResult(
            success=False,
            error="Design agent not registered"
        )
    
    async def _process_voice_input(self, message: str) -> AgentResult:
        """Process voice input."""
        if AgentType.VOICE in self.agents:
            return await self.agents[AgentType.VOICE].process(message)
        return AgentResult(
            success=False,
            error="Voice agent not registered"
        )
    
    async def _process_translation(
        self,
        message: str,
        target_language: str
    ) -> AgentResult:
        """Process translation request."""
        if AgentType.TRANSLATION in self.agents:
            return await self.agents[AgentType.TRANSLATION].translate(
                message, target_language
            )
        return AgentResult(
            success=False,
            error="Translation agent not registered"
        )
    
    async def _process_llm(
        self,
        message: str,
        context: Optional[Dict[str, Any]]
    ) -> AgentResult:
        """Process with LLM agent."""
        if AgentType.LLM in self.agents:
            return await self.agents[AgentType.LLM].generate(message, context)
        return AgentResult(
            success=False,
            error="LLM agent not registered"
        )


# Global orchestrator instance
orchestrator = OrchestratorAgent()
