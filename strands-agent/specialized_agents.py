"""
Specialized Tool Agents using existing ResearchAgent and CodingAgent
"""
from strands import tool
from agents import ResearchAgent, CodingAgent

# Initialize the existing agents
research_agent = ResearchAgent()
coding_agent = CodingAgent()

@tool
def research_assistant(query: str) -> str:
    """
    Process and respond to research-related queries with detailed analysis.
    Uses the existing ResearchAgent for research, analysis, and information gathering.

    Args:
        query: A research question requiring factual information, analysis, or insights

    Returns:
        A detailed research answer with analysis and insights
    """
    try:
        result = research_agent(query)
        return str(result)
    except Exception as e:
        return f"Error in research assistant: {str(e)}"

@tool
def coding_assistant(query: str) -> str:
    """
    Handle code-related queries including analysis, reviews, and programming help.
    Uses the existing CodingAgent for code analysis, reviews, and development tasks.

    Args:
        query: A coding question, code to analyze, or programming problem

    Returns:
        Code analysis, suggestions, or programming assistance
    """
    try:
        result = coding_agent(query)
        return str(result)
    except Exception as e:
        return f"Error in coding assistant: {str(e)}"
