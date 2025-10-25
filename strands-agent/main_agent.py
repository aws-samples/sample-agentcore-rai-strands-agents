from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent
from specialized_agents import research_assistant, coding_assistant
from guardrail_utils import get_guardrail_id

app = BedrockAgentCoreApp()

# Define the orchestrator system prompt with clear tool selection guidance
ORCHESTRATOR_SYSTEM_PROMPT = """
You are an intelligent assistant orchestrator that MUST route queries to specialized agents using the available tools.

IMPORTANT: You MUST use the appropriate tool for each query. Do NOT answer directly unless it's a simple greeting.

Tool Selection Rules:
- For research questions, factual information, analysis, comparisons, summaries → ALWAYS use the research_assistant tool
- For code analysis, programming help, code reviews, debugging, refactoring → ALWAYS use the coding_assistant tool
- For simple greetings like "hello" or "hi" → You may answer directly

Examples:
- "What is machine learning?" → Use research_assistant tool
- "Explain neural networks" → Use research_assistant tool  
- "Debug this Python code" → Use coding_assistant tool
- "How do I write a function?" → Use coding_assistant tool
- "Hello" → Answer directly with a brief greeting

ALWAYS prefer using tools over direct answers for substantive questions.
"""

# Create orchestrator agent with specialized agents as tools
# Get guardrail ID from Parameter Store (automatically deployed by CDK)
guardrail_id = get_guardrail_id()

orchestrator = Agent(
    system_prompt=ORCHESTRATOR_SYSTEM_PROMPT,
    tools=[research_assistant, coding_assistant],
    guardrail_id=guardrail_id
)

@app.entrypoint
def invoke(payload):
    """Your AI agent function with intelligent orchestrator routing"""
    user_message = payload.get("prompt", "Hello! How can I help you today?")
    
    # Use the orchestrator to handle the request
    try:
        response = orchestrator(user_message)
        
        # Extract tool usage information from the response metrics
        tools_used = []
        if hasattr(response, 'metrics') and response.metrics and hasattr(response.metrics, 'tool_metrics'):
            for tool_name, tool_metric in response.metrics.tool_metrics.items():
                tools_used.append({
                    "tool_name": tool_name,
                    "tool_description": get_tool_description(tool_name),
                    "call_count": tool_metric.call_count,
                    "success_count": tool_metric.success_count,
                    "total_time": f"{tool_metric.total_time:.2f}ms"
                })
        
        # Extract the actual message content
        message_content = response.message
        if hasattr(response.message, 'content') and isinstance(response.message.content, list):
            # Extract text from the content list
            text_parts = [item.get('text', '') for item in response.message.content if item.get('text')]
            message_content = '\n'.join(text_parts)
        elif hasattr(response.message, 'content'):
            message_content = response.message.content
        
        return {
            "result": message_content,
            "orchestrator": "Strands Agents SDK Orchestrator",
            "tools_used": tools_used if tools_used else ["Direct response (no tools used)"]
        }
    except Exception as e:
        return {
            "result": f"Error in orchestrator: {str(e)}",
            "orchestrator": "Strands Agents SDK Orchestrator",
            "tools_used": []
        }

def get_tool_description(tool_name: str) -> str:
    """Get description for a tool name"""
    descriptions = {
        "research_assistant": "Research Agent - For research, analysis, and information gathering",
        "coding_assistant": "Coding Agent - For code analysis, reviews, and programming help"
    }
    return descriptions.get(tool_name, f"Unknown tool: {tool_name}")

if __name__ == "__main__":
    app.run()
