"""
Specialized Tool Agents using existing ResearchAgent and CodingAgent
"""
from strands import tool, Agent
from strands.models import BedrockModel
from guardrail_utils import get_guardrail_id

# System prompts for specialized agents
RESEARCH_SYSTEM_PROMPT = """
You are a research assistant specialized in finding information, analyzing documents, and providing insights on various topics.
You excel at research, fact-finding, analysis, comparisons, and providing comprehensive explanations.
Always provide thorough, well-structured responses with relevant details and context.
"""

CODING_SYSTEM_PROMPT = """
You are a coding assistant specialized in code analysis, programming help, debugging, and software development.
You excel at code reviews, explaining programming concepts, debugging issues, and suggesting improvements.
Always provide clear, practical coding solutions with explanations.
"""

@tool
def research_assistant(query: str) -> str:
    """
    Process and respond to research-related queries with detailed analysis.
    Uses a specialized research agent for research, analysis, and information gathering.

    Args:
        query: A research question requiring factual information, analysis, or insights

    Returns:
        A detailed research answer with analysis and insights
    """
    try:
        print("Routed to Research Assistant")
        
        # Get guardrail configuration
        guardrail_id = get_guardrail_id()
        model = BedrockModel(
            model_id="anthropic.claude-3-5-sonnet-20241022-v2:0",
            guardrail_id=guardrail_id,
            guardrail_version="DRAFT",
            guardrail_trace="enabled",
        )
        
        # Create fresh research agent instance
        research_agent = Agent(
            system_prompt=RESEARCH_SYSTEM_PROMPT,
            model=model
        )
        
        # Format query for research context
        formatted_query = f"Please provide a comprehensive research response to: {query}"
        
        # Get response from research agent
        response = research_agent(formatted_query)
        
        # Extract text content from response
        if hasattr(response, 'message'):
            if hasattr(response.message, 'content') and isinstance(response.message.content, list):
                text_parts = [item.get('text', '') for item in response.message.content if item.get('text')]
                return '\n'.join(text_parts)
            elif hasattr(response.message, 'content'):
                return str(response.message.content)
            else:
                return str(response.message)
        else:
            return str(response)
            
    except Exception as e:
        return f"Error in research assistant: {str(e)}"

@tool
def coding_assistant(query: str) -> str:
    """
    Handle code-related queries including analysis, reviews, and programming help.
    Uses a specialized coding agent for code analysis, reviews, and development tasks.

    Args:
        query: A coding question, code to analyze, or programming problem

    Returns:
        Code analysis, suggestions, or programming assistance
    """
    try:
        print("Routed to Coding Assistant")
        
        # Get guardrail configuration
        guardrail_id = get_guardrail_id()
        model = BedrockModel(
            model_id="anthropic.claude-3-5-sonnet-20241022-v2:0",
            guardrail_id=guardrail_id,
            guardrail_version="DRAFT",
            guardrail_trace="enabled",
        )
        
        # Create fresh coding agent instance
        coding_agent = Agent(
            system_prompt=CODING_SYSTEM_PROMPT,
            model=model
        )
        
        # Format query for coding context
        formatted_query = f"Please provide coding assistance for: {query}"
        
        # Get response from coding agent
        response = coding_agent(formatted_query)
        
        # Extract text content from response
        if hasattr(response, 'message'):
            if hasattr(response.message, 'content') and isinstance(response.message.content, list):
                text_parts = [item.get('text', '') for item in response.message.content if item.get('text')]
                return '\n'.join(text_parts)
            elif hasattr(response.message, 'content'):
                return str(response.message.content)
            else:
                return str(response.message)
        else:
            return str(response)
            
    except Exception as e:
        return f"Error in coding assistant: {str(e)}"
