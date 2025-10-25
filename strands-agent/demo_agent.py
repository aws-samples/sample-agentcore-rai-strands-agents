from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent
from strands.models import BedrockModel
from specialized_agents import research_assistant, coding_assistant
from guardrail_utils import get_guardrail_id

app = BedrockAgentCoreApp()

# Define the orchestrator system prompt with clear tool selection guidance
ORCHESTRATOR_SYSTEM_PROMPT = """
You are an intelligent assistant orchestrator that routes queries to specialized agents using the available tools.

IMPORTANT TOOL USAGE RULES:
1. For simple greetings like "hello", "hi", "hey" → Answer directly with a brief, friendly greeting
2. For research questions, factual information, analysis, comparisons, summaries → Use the research_assistant tool
3. For code analysis, programming help, code reviews, debugging, refactoring → Use the coding_assistant tool

When using tools:
- Call the appropriate tool once with the user's query
- Wait for the tool result
- Provide a natural response based on the tool's output

Examples:
- "hello" → "Hello! I'm here to help you with research and coding questions. What can I assist you with today?"
- "What is machine learning?" → Use research_assistant tool
- "Explain neural networks" → Use research_assistant tool  
- "Debug this Python code" → Use coding_assistant tool
- "How do I write a function?" → Use coding_assistant tool

For simple greetings, respond directly. For all other substantive questions, use the appropriate specialized tool.
"""

# Create orchestrator agent with specialized agents as tools
# Get guardrail ID from Parameter Store (automatically deployed by CDK)
guardrail_id = get_guardrail_id()

# Create BedrockModel with proper guardrail configuration (per Strands docs)
model = BedrockModel(
    model_id="anthropic.claude-3-5-sonnet-20241022-v2:0",
    guardrail_id=guardrail_id,                # Your Bedrock guardrail ID from Parameter Store
    guardrail_version="DRAFT",                # Guardrail version  
    guardrail_trace="enabled",                # Enable trace info for debugging
)

# Log that we're using the guardrail
print(f"🛡️ GUARDRAIL ACTIVE: Using Bedrock Guardrail ID: {guardrail_id}, Version: DRAFT, Trace: enabled")

orchestrator = Agent(
    system_prompt=ORCHESTRATOR_SYSTEM_PROMPT,
    tools=[research_assistant, coding_assistant],
    model=model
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
