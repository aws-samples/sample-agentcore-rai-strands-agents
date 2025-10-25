"""
Research Agent - A specialized strands agent for research and analysis tasks
"""
from strands import Agent
from strands.models import BedrockModel
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guardrail_utils import get_guardrail_id


class ResearchAgent:
    """A specialized agent for research and analysis tasks"""
    
    def __init__(self):
        # Get guardrail ID from Parameter Store (automatically deployed by CDK)
        guardrail_id = get_guardrail_id()
        
        # Create BedrockModel with proper guardrail configuration (per Strands docs)
        model = BedrockModel(
            guardrail_id=guardrail_id,             # Your Bedrock guardrail ID from Parameter Store
            guardrail_version="DRAFT",             # Guardrail version  
            guardrail_trace="enabled",             # Enable trace info for debugging
        )
        
        self.agent = Agent(
            name="Research Assistant",
            description="I am a research assistant that can help you find information, analyze documents, and provide insights on various topics.",
            model=model
        )
    
    def research_topic(self, topic: str, depth: str = "basic") -> str:
        """
        Research a specific topic with varying levels of depth
        
        Args:
            topic: The topic to research
            depth: Level of research depth ("basic", "detailed", "comprehensive")
        
        Returns:
            Research findings and analysis
        """
        if depth == "basic":
            prompt = f"Provide a basic overview of {topic}. Include key facts and main concepts."
        elif depth == "detailed":
            prompt = f"Conduct detailed research on {topic}. Include background, current state, key players, and recent developments."
        else:  # comprehensive
            prompt = f"Perform comprehensive research on {topic}. Include historical context, current trends, future outlook, pros/cons, and expert opinions."
        
        result = self.agent(prompt)
        return result.message
    
    def analyze_document(self, document_content: str, analysis_type: str = "summary") -> str:
        """
        Analyze a document with different analysis types
        
        Args:
            document_content: The content to analyze
            analysis_type: Type of analysis ("summary", "key_points", "sentiment", "insights")
        
        Returns:
            Analysis results
        """
        if analysis_type == "summary":
            prompt = f"Summarize the following document:\n\n{document_content}"
        elif analysis_type == "key_points":
            prompt = f"Extract the key points from this document:\n\n{document_content}"
        elif analysis_type == "sentiment":
            prompt = f"Analyze the sentiment and tone of this document:\n\n{document_content}"
        else:  # insights
            prompt = f"Provide insights and analysis of this document:\n\n{document_content}"
        
        result = self.agent(prompt)
        return result.message
    
    def compare_topics(self, topic1: str, topic2: str) -> str:
        """
        Compare two topics and provide analysis
        
        Args:
            topic1: First topic to compare
            topic2: Second topic to compare
        
        Returns:
            Comparative analysis
        """
        prompt = f"Compare and contrast {topic1} and {topic2}. Highlight similarities, differences, advantages, and disadvantages of each."
        result = self.agent(prompt)
        return result.message
    
    def __call__(self, message: str) -> str:
        """Allow the agent to be called directly"""
        result = self.agent(message)
        return result.message
