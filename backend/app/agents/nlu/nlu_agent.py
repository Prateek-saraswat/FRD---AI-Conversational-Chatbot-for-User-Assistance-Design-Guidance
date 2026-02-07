"""NLU (Natural Language Understanding) agent for intent detection and entity extraction."""
from typing import Dict, Any, List, Optional
from dataclasses import dataclass
import re
import logging

logger = logging.getLogger(__name__)


@dataclass
class Intent:
    """Detected intent."""
    name: str
    confidence: float
    description: str


@dataclass
class Entity:
    """Extracted entity."""
    type: str
    value: str
    confidence: float
    start: int
    end: int


class NLUAgent:
    """Natural Language Understanding agent."""
    
    # Predefined intents
    INTENTS = {
        "greeting": {
            "keywords": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"],
            "description": "User is greeting the bot"
        },
        "farewell": {
            "keywords": ["bye", "goodbye", "see you", "later", "quit", "exit"],
            "description": "User is ending the conversation"
        },
        "knowledge_query": {
            "keywords": ["what is", "how does", "explain", "tell me about", "describe"],
            "description": "User is asking for information"
        },
        "sql_query": {
            "keywords": ["show", "list", "find", "count", "total", "sum", "average"],
            "description": "User wants to query database"
        },
        "design_request": {
            "keywords": ["change", "style", "theme", "color", "layout", "design"],
            "description": "User wants to customize design"
        },
        "voice_input": {
            "keywords": ["record", "voice", "speech", "audio", "microphone"],
            "description": "User wants to input voice"
        },
        "translation_request": {
            "keywords": ["translate", "in spanish", "in french", "in german", "in hindi"],
            "description": "User wants translation"
        },
        "feedback": {
            "keywords": ["good", "bad", "helpful", "not helpful", "rating", "feedback"],
            "description": "User is providing feedback"
        },
        "help": {
            "keywords": ["help", "assist", "support", "what can you do"],
            "description": "User is asking for help"
        }
    }
    
    # Entity patterns
    ENTITY_PATTERNS = {
        "date": r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b|\b(today|tomorrow|yesterday|this week|next week)\b',
        "time": r'\b\d{1,2}:\d{2}\s*(am|pm)?\b|\b(morning|afternoon|evening|night)\b',
        "number": r'\b\d+(\.\d+)?\b',
        "email": r'\b[\w.-]+@[\w.-]+\.\w+\b',
        "phone": r'\b\+?[\d\s()-]{10,}\b',
        "url": r'https?://[\w.-]+(?:\.[\w.-]+)+[^\s]*',
        "person": r'\b(Mr\.|Mrs\.|Ms\.|Dr\.|Professor\s+)?[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b',
        "location": r'\b(city|country|place|location)\s+[:\s]\s*\w+|\b(New York|London|Paris|Tokyo|India|USA|UK)\b',
        "currency": r'\$[\d,]+(\.\d{2})?|USD\s*[\d,]+(\.\d{2})?'
    }
    
    def __init__(self):
        """Initialize the NLU agent."""
        logger.info("NLU agent initialized")
    
    async def process(self, message: str) -> Dict[str, Any]:
        """Process a message and extract intent and entities."""
        try:
            # Detect intent
            intent = self._detect_intent(message)
            
            # Extract entities
            entities = self._extract_entities(message)
            
            # Detect language (simple heuristic)
            language = self._detect_language(message)
            
            return {
                "intent": intent.name,
                "intent_description": intent.description,
                "confidence": intent.confidence,
                "entities": [e.__dict__ for e in entities],
                "language": language
            }
        except Exception as e:
            logger.error(f"NLU processing error: {e}")
            return {
                "intent": "unknown",
                "confidence": 0.0,
                "entities": [],
                "language": "en"
            }
    
    def _detect_intent(self, message: str) -> Intent:
        """Detect the intent of a message."""
        message_lower = message.lower()
        
        best_intent = Intent(
            name="general",
            confidence=0.3,
            description="General conversation"
        )
        
        for intent_name, intent_info in self.INTENTS.items():
            for keyword in intent_info["keywords"]:
                if keyword in message_lower:
                    # Calculate confidence based on keyword position
                    pos = message_lower.find(keyword)
                    position_bonus = 1.0 - (pos / len(message_lower)) if pos > 0 else 1.0
                    confidence = min(0.95, 0.5 + position_bonus * 0.3)
                    
                    if confidence > best_intent.confidence:
                        best_intent = Intent(
                            name=intent_name,
                            confidence=confidence,
                            description=intent_info["description"]
                        )
                    break
        
        return best_intent
    
    def _extract_entities(self, message: str) -> List[Entity]:
        """Extract entities from a message."""
        entities = []
        
        for entity_type, pattern in self.ENTITY_PATTERNS.items():
            matches = re.finditer(pattern, message, re.IGNORECASE)
            for match in matches:
                entities.append(Entity(
                    type=entity_type,
                    value=match.group(),
                    confidence=0.9,
                    start=match.start(),
                    end=match.end()
                ))
        
        return entities
    
    def _detect_language(self, message: str) -> str:
        """Detect the language of a message."""
        # Simple keyword-based detection
        languages = {
            "hi": ["हिन्दी", "नमस्ते", "धन्यवाद", "भारत"],
            "es": ["hola", "gracias", "cómo", "españa", "mexico"],
            "fr": ["bonjour", "merci", "comment", "france"],
            "de": ["hallo", "danke", "wie", "deutschland"],
            "zh": ["你好", "谢谢", "中国", "中文"],
            "ja": ["こんにちは", "ありがとう", "日本", "中文"],
            "pt": ["olá", "obrigado", "brasil", "portugal"]
        }
        
        message_lower = message.lower()
        for lang, keywords in languages.items():
            for keyword in keywords:
                if keyword in message_lower:
                    return lang
        
        return "en"  # Default to English
    
    def add_custom_intent(self, name: str, keywords: List[str], description: str):
        """Add a custom intent."""
        self.INTENTS[name] = {
            "keywords": keywords,
            "description": description
        }
    
    def add_custom_entity(self, name: str, pattern: str):
        """Add a custom entity pattern."""
        self.ENTITY_PATTERNS[name] = pattern


# Export agent instance
nlu_agent = NLUAgent()
