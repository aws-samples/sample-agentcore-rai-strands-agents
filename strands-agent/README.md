# Strands Agent Project

A multi-agent system built with Strands Agents SDK and BedrockAgentCore, featuring intelligent orchestration between specialized research and coding agents.

## Project Structure

```
strands-agent/
├── agents/
│   ├── __init__.py              # Agent exports
│   ├── research_agent.py        # Research specialist agent
│   └── coding_agent.py          # Coding specialist agent
├── specialized_agents.py        # @tool wrappers for orchestrator
├── demo_agent.py               # Orchestrator with BedrockAgentCore
├── pyproject.toml              # Project dependencies
└── README.md                   # This file
```

## Architecture

This project implements the "Agents as Tools" pattern using Strands Agents SDK:

- **Orchestrator Agent**: Intelligently routes queries to specialized agents
- **Research Agent**: Handles research, analysis, and information gathering
- **Coding Agent**: Manages code analysis, reviews, and programming help

## Features

- ✅ **Intelligent Routing**: AI-powered decision making for agent selection
- ✅ **Tool Usage Tracking**: Reports which tools were used to resolve queries
- ✅ **Strands Agents SDK Integration**: Uses `@tool` decorator pattern
- ✅ **BedrockAgentCore Compatible**: Ready for AWS deployment
- ✅ **Specialized Agents**: Domain-specific expertise for better results

## Installation

1. **Clone and navigate to the project:**
   ```bash
   cd /path/to/strands-agent
   ```

2. **Create and activate virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Local Development

### Running the Agent Locally

```bash
# Activate environment
source .venv/bin/activate

# Run the agent
python demo_agent.py
```

### Testing the Orchestrator

The orchestrator automatically routes requests to appropriate agents:

- **Research queries** → `research_assistant` tool
- **Code queries** → `coding_assistant` tool
- **Simple greetings** → Direct response

Example payloads:
```python
# Research query (auto-routed to research agent)
{"prompt": "What are the latest trends in artificial intelligence?"}

# Coding query (auto-routed to coding agent)
{"prompt": "How do I optimize this Python function for performance?"}
```

## AWS Deployment with AgentCore

### Prerequisites

- AWS CLI configured with appropriate permissions
- Docker installed (for containerization)
- BedrockAgentCore CLI installed

### Configuration Steps

1. **Activate the virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

2. **Configure AgentCore for AWS deployment:**
   ```bash
   agentcore configure -e demo_agent.py
   ```

3. **Follow the interactive configuration:**
   ```
   Configuring Bedrock AgentCore...
   Entrypoint parsed: file=/path/to/demo_agent.py, bedrock_agentcore_name=demo_agent
   Agent name: demo_agent

   🔐 Execution Role
   Press Enter to auto-create execution role, or provide execution role ARN/name to use existing
   Execution role ARN/name (or press Enter to auto-create):
   ✓ Will auto-create execution role

   🏗️  ECR Repository
   Press Enter to auto-create ECR repository, or provide ECR Repository URI to use existing
   ECR Repository URI (or press Enter to auto-create):
   ✓ Will auto-create ECR repository

   🔍 Detected dependency file: pyproject.toml
   Press Enter to use this file, or type a different path (use Tab for autocomplete):
   Path or Press Enter to use detected dependency file:
   ✓ Using detected file: pyproject.toml

   🔐 Authorization Configuration
   By default, Bedrock AgentCore uses IAM authorization.
   Configure OAuth authorizer instead? (yes/no) [no]:
   ✓ Using default IAM authorization
   ```

   **Important:** After configuration, you may need to add ECR permissions to the CodeBuild role that will be created during deployment. If you encounter ECR permission errors during `agentcore launch`, run:
   ```bash
   # This command will be needed after the first launch attempt if ECR errors occur
   aws iam attach-role-policy \
     --role-name AmazonBedrockAgentCoreSDKCodeBuild-us-west-2-<SUFFIX> \
     --policy-arn arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryPowerUser \
     --region us-west-2
   ```
   Replace `<SUFFIX>` with the actual suffix from your CodeBuild role name (visible in any error message).

4. **Configuration Success:**
   ```
   ╭─────────────────────────────────────── Configuration Success ───────────────────────────────────────╮
   │ Configuration Complete                                                                               │
   │                                                                                                      │
   │ Agent Details:                                                                                       │
   │ Agent Name: demo_agent                                                                               │
   │ Runtime: Docker                                                                                      │
   │ Region: us-west-2                                                                                    │
   │ Account: ************                                                                                │
   │                                                                                                      │
   │ Configuration:                                                                                       │
   │ Execution Role: None                                                                                 │
   │ ECR Repository: Auto-create                                                                          │
   │ Authorization: IAM (default)                                                                         │
   │                                                                                                      │
   │ 📄 Config saved to: .bedrock_agentcore.yaml                                                          │
   │                                                                                                      │
   │ Next Steps:                                                                                          │
   │    agentcore launch                                                                                  │
   ╰──────────────────────────────────────────────────────────────────────────────────────────────────────╯
   ```

### Deployment

5. **Launch the agent to AWS:**
   ```bash
   agentcore launch
   ```

   The deployment process will show detailed progress:

   ```
   🚀 Launching Bedrock AgentCore (codebuild mode - RECOMMENDED)...
      • Build ARM64 containers in the cloud with CodeBuild
      • No local Docker required (DEFAULT behavior)
      • Production-ready deployment

   💡 Deployment options:
      • agentcore launch                → CodeBuild (current)
      • agentcore launch --local        → Local development
      • agentcore launch --local-build  → Local build + cloud deploy

   Starting CodeBuild ARM64 deployment for agent 'demo_agent' to account ************ (us-west-2)
   Setting up AWS resources (ECR repository, execution roles)...
   Getting or creating ECR repository for agent: demo_agent
   Repository doesn't exist, creating new ECR repository: bedrock-agentcore-demo_agent
   ✅ ECR repository available: ************.dkr.ecr.us-west-2.amazonaws.com/bedrock-agentcore-demo_agent
   
   Getting or creating execution role for agent: demo_agent
   Using AWS region: us-west-2, account ID: ************
   Role name: AmazonBedrockAgentCoreSDKRuntime-us-west-2-********
   Role doesn't exist, creating new execution role: AmazonBedrockAgentCoreSDKRuntime-us-west-2-********
   ✓ Role created: arn:aws:iam::************:role/AmazonBedrockAgentCoreSDKRuntime-us-west-2-********
   ✓ Execution policy attached: BedrockAgentCoreRuntimeExecutionPolicy-demo_agent
   ✅ Execution role available: arn:aws:iam::************:role/AmazonBedrockAgentCoreSDKRuntime-us-west-2-********
   
   Preparing CodeBuild project and uploading source...
   Getting or creating CodeBuild execution role for agent: demo_agent
   Role name: AmazonBedrockAgentCoreSDKCodeBuild-us-west-2-********
   CodeBuild role doesn't exist, creating new role: AmazonBedrockAgentCoreSDKCodeBuild-us-west-2-********
   ✓ Role created: arn:aws:iam::************:role/AmazonBedrockAgentCoreSDKCodeBuild-us-west-2-********
   ✓ Policy attached: CodeBuildExecutionPolicy
   
   Using .dockerignore with 44 patterns
   Uploaded source to S3: demo_agent/source.zip
   Created CodeBuild project: bedrock-agentcore-demo_agent-builder
   Starting CodeBuild build (this may take several minutes)...
   
   🔄 QUEUED started (total: 0s)
   ✅ QUEUED completed in 1.0s
   🔄 PROVISIONING started (total: 1s)
   ✅ PROVISIONING completed in 7.5s
   🔄 DOWNLOAD_SOURCE started (total: 9s)
   ✅ DOWNLOAD_SOURCE completed in 2.1s
   🔄 BUILD started (total: 11s)
   ✅ BUILD completed in 17.5s
   🔄 POST_BUILD started (total: 28s)
   ✅ POST_BUILD completed in 10.7s
   🔄 COMPLETED started (total: 39s)
   ✅ COMPLETED completed in 1.1s
   🎉 CodeBuild completed successfully in 0m 39s
   
   Deploying to Bedrock AgentCore...
   ✅ Agent created/updated: arn:aws:bedrock-agentcore:us-west-2:************:runtime/demo_agent-**********
   Polling for endpoint to be ready...
   Agent endpoint: arn:aws:bedrock-agentcore:us-west-2:************:runtime/demo_agent-**********/runtime-endpoint/DEFAULT
   ```

6. **Deployment Success:**
   ```
   ╭─────────────────────────────────────── Deployment Success ───────────────────────────────────────╮
   │ ✅ CodeBuild Deployment Successful!                                                              │
   │                                                                                                   │
   │ Agent Details:                                                                                    │
   │ Agent Name: demo_agent                                                                            │
   │ Agent ARN: arn:aws:bedrock-agentcore:us-west-2:XXXX:runtime/demo_agent-XXXXXXXXXX                │
   │                                                                                                   │
   │ Next Steps:                                                                                       │
   │    agentcore status                                                                               │
   │    agentcore invoke '{"prompt": "Hello"}'                                                         │
   ╰───────────────────────────────────────────────────────────────────────────────────────────────────╯
   ```

## Testing the Deployed Agent

### Check Agent Status
```bash
agentcore status
```

### Test Agent Invocation
```bash
# Simple greeting
agentcore invoke '{"prompt": "Hello"}'

# Research query
agentcore invoke '{"prompt": "What is machine learning?"}'

# Coding query
agentcore invoke '{"prompt": "Analyze this Python code: def hello(): print(\"world\")"}'
```

## Troubleshooting

### Common Issues

**1. Agent already exists error:**
```
Agent 'demo_agent' already exists and auto_update_on_conflict is disabled
```
**Solution:** Use the auto-update flag:
```bash
agentcore launch --auto-update-on-conflict
```

**2. ECR permission errors during CodeBuild:**
```
User is not authorized to perform: ecr:InitiateLayerUpload
```
**Solution:** Add ECR permissions to CodeBuild role:
```bash
aws iam attach-role-policy \
  --role-name AmazonBedrockAgentCoreSDKCodeBuild-us-west-2-<SUFFIX> \
  --policy-arn arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryPowerUser \
  --region us-west-2
```

**3. Import errors with guardrail_utils:**
```
ModuleNotFoundError: No module named 'guardrail_utils'
```
**Solution:** Ensure the guardrail_utils.py file exists in the project root and the import paths are correct.

**4. Debugging CodeBuild failures:**
If CodeBuild fails, check CloudWatch logs:
```bash
# Find the CodeBuild log group
aws logs describe-log-groups --log-group-name-prefix "/aws/codebuild/bedrock-agentcore-demo_agent" --region us-west-2

# Get the latest log stream
aws logs describe-log-streams --log-group-name "/aws/codebuild/bedrock-agentcore-demo_agent-builder" --order-by LastEventTime --descending --max-items 1 --region us-west-2

# View the actual error logs (replace LOG_STREAM_NAME with the stream name from above)
aws logs get-log-events --log-group-name "/aws/codebuild/bedrock-agentcore-demo_agent-builder" --log-stream-name "LOG_STREAM_NAME" --region us-west-2
```

### Verification Commands

```bash
# Check agent status
agentcore status

# View agent logs
aws logs tail /aws/bedrock-agentcore/runtimes/demo_agent-XXXXXXXXXX-DEFAULT --since 1h

# Check AWS resources
aws sts get-caller-identity
aws ecr describe-repositories --region us-west-2
```

## Cleanup

### Delete the Agent
```bash
agentcore destroy
```

### Clean Up ECR Repository (Optional)
```bash
aws ecr delete-repository --repository-name bedrock-agentcore-demo_agent --force --region us-west-2
```───────────────────────────── Deployment Success ───────────────────────────────────────╮
   │ ✅ CodeBuild Deployment Successful!                                                              │
   │                                                                                                   │
   │ Agent Details:                                                                                    │
   │ Agent Name: demo_agent                                                                            │
   │ Agent ARN: arn:aws:bedrock-agentcore:us-west-2:************:runtime/demo_agent-**********         │
   │ ECR URI: ************.dkr.ecr.us-west-2.amazonaws.com/bedrock-agentcore-demo_agent:latest        │
   │ CodeBuild ID: bedrock-agentcore-demo_agent-builder:********-****-****-****-************          │
   │                                                                                                   │
   │ 🚀 ARM64 container deployed to Bedrock AgentCore                                                 │
   │                                                                                                   │
   │ Next Steps:                                                                                       │
   │    agentcore status                                                                               │
   │    agentcore invoke '{"prompt": "Hello"}'                                                         │
   │                                                                                                   │
   │ 📋 CloudWatch Logs:                                                                               │
   │    /aws/bedrock-agentcore/runtimes/demo_agent-**********-DEFAULT                                 │
   │                                                                                                   │
   │ 💡 Tail logs with:                                                                                │
   │    aws logs tail /aws/bedrock-agentcore/runtimes/demo_agent-**********-DEFAULT --follow          │
   ╰───────────────────────────────────────────────────────────────────────────────────────────────────╯
   ```

### Post-Deployment Commands

After successful deployment, you can:

- **Check agent status:**
  ```bash
  agentcore status
  ```

  Example output:
  ```
  ╭─────────────────────────────────────── Agent Status: demo_agent ───────────────────────────────────────╮
  │ Ready - Agent deployed and endpoint available                                                            │
  │                                                                                                          │
  │ Agent Details:                                                                                           │
  │ Agent Name: demo_agent                                                                                   │
  │ Agent ARN: arn:aws:bedrock-agentcore:us-west-2:************:runtime/demo_agent-**********                │
  │ Endpoint: DEFAULT (READY)                                                                                │
  │ Region: us-west-2 | Account: ************                                                                │
  │                                                                                                          │
  │ Deployment Info:                                                                                         │
  │ Created: 2025-09-14 22:05:29.419910+00:00                                                                │
  │ Last Updated: 2025-09-14 22:06:01.265858+00:00                                                           │
  │                                                                                                          │
  │ 📋 CloudWatch Logs:                                                                                      │
  │    /aws/bedrock-agentcore/runtimes/demo_agent-**********-DEFAULT                                         │
  │                                                                                                          │
  │ 💡 Tail logs with:                                                                                       │
  │    aws logs tail /aws/bedrock-agentcore/runtimes/demo_agent-**********-DEFAULT --follow                 │
  │                                                                                                          │
  │ Ready to invoke:                                                                                         │
  │    agentcore invoke '{"prompt": "Hello"}'                                                                │
  ╰──────────────────────────────────────────────────────────────────────────────────────────────────────────╯
  ```

- **Test the deployed agent:**
  ```bash
  # Test coding agent functionality
  agentcore invoke '{"prompt": "Analyze this Python code: def hello(): print(\"world\")"}'
  ```

  Example response:
  ```
  ╭─────────────────────────────────────────────── demo_agent ───────────────────────────────────────────────╮
  │ Session: ********-****-****-****-************                                                            │
  │ Request ID: ********-****-****-****-************                                                         │
  │ ARN: arn:aws:bedrock-agentcore:us-west-2:************:runtime/demo_agent-**********                      │
  │ Logs: aws logs tail /aws/bedrock-agentcore/runtimes/demo_agent-**********-DEFAULT --follow               │
  ╰───────────────────────────────────────────────────────────────────────────────────────────────────────────╯

  Response:
  {
    "result": {
      "role": "assistant", 
      "content": [
        {
          "text": "The coding assistant has provided a comprehensive analysis of your Python function. Here are the key points:\n\n**Function Overview:**\n- Simple function named `hello()` with no parameters\n- Prints \"world\" to the console when called\n- Returns `None` implicitly (no return statement)\n\n**Key Characteristics:**\n- **Parameterless**: Takes no input arguments\n- **Side effect function**: Produces output rather than returning a value\n- **Basic structure**: Minimal complexity, good for learning purposes\n\n**Potential Improvements:**\nThe analysis suggests several ways you could enhance this code:\n- Use a more descriptive function name like `print_greeting()`\n- Return a value instead of printing directly\n- Add parameters to make it more flexible\n\n**Usage:**\nSimply call `hello()` to execute the function and see \"world\" printed to the console.\n\nThis is a perfectly valid, albeit simple, Python function that demonstrates basic function definition and the use of the `print()` function."
        }
      ]
    },
    "orchestrator": "Strands Agents SDK Orchestrator", 
    "tools_used": [
      {
        "tool_name": "coding_assistant", 
        "tool_description": "Coding Agent - For code analysis, reviews, and programming help", 
        "call_count": 1, 
        "success_count": 1, 
        "total_time": "5.94ms"
      }
    ]
  }
  ```

  Additional test examples:
  ```bash
  # Test research agent functionality
  agentcore invoke '{"prompt": "What is machine learning?"}'
  
  # Test simple greeting (direct response)
  agentcore invoke '{"prompt": "Hello"}'
  ```

- **Monitor logs:**
  ```bash
  aws logs tail /aws/bedrock-agentcore/runtimes/demo_agent-**********-DEFAULT --log-stream-name-prefix "2025/09/14/[runtime-logs]" --since 1h
  ```

  Example log output:
  ```
  2025-09-14T22:09:34.546000+00:00 2025/09/14/[runtime-logs]******** 2025-09-14 22:09:34,545 - bedrock_agentcore.app - INFO - [rid:********-****-****-****-************] [sid:********-****-****-****-************] Invocation completed successfully (14.505s)
  ```

### Verification of Tool Usage

The response shows successful tool usage tracking:
- ✅ **Tool Selection**: Correctly routed to `coding_assistant` for code analysis
- ✅ **Performance Metrics**: Tool execution time (5.94ms) and success count
- ✅ **Orchestrator Integration**: Proper BedrockAgentCore integration
- ✅ **Response Format**: Structured JSON with tool usage information

### Generated Files

The configuration and deployment process creates:
- `Dockerfile` - Container configuration
- `.dockerignore` - Docker ignore patterns
- `.bedrock_agentcore.yaml` - AgentCore configuration

### Deployment Process Overview

The `agentcore launch` command performs these steps:

1. **Resource Setup**: Creates ECR repository and IAM execution roles
2. **CodeBuild Setup**: Creates CodeBuild project and execution role
3. **Source Upload**: Packages and uploads source code to S3
4. **Container Build**: Uses CodeBuild to create ARM64 container
5. **Deployment**: Deploys container to Bedrock AgentCore
6. **Endpoint Creation**: Sets up runtime endpoint for invocation

### Platform Notes

⚠️ **Platform Compatibility**: If you see a platform mismatch warning (linux/amd64 vs linux/arm64), refer to the [AWS documentation](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/getting-started-custom.html) for deployment options and workarounds.

### Deployment Options

- **CodeBuild (Recommended)**: `agentcore launch` - Builds ARM64 containers in the cloud
- **Local Development**: `agentcore launch --local` - For local testing
- **Local Build + Cloud Deploy**: `agentcore launch --local-build` - Build locally, deploy to cloud

## Usage Examples

### Research Agent Examples

```python
# Basic research
{"prompt": "Explain quantum computing principles"}

# Comparative analysis
{"prompt": "Compare React vs Vue.js frameworks"}

# Document analysis
{"prompt": "Summarize the key points from this research paper: [content]"}
```

### Coding Agent Examples

```python
# Code analysis
{"prompt": "Analyze this Python function for performance issues: [code]"}

# Code review
{"prompt": "Review this pull request diff: [diff]"}

# Debugging help
{"prompt": "Help me debug this error: [error message]"}
```

## Response Format

The orchestrator returns responses with tool usage information:

```json
{
  "result": "Agent response content...",
  "orchestrator": "Strands Agents SDK Orchestrator",
  "tools_used": [
    {
      "tool_name": "research_assistant",
      "tool_description": "Research Agent - For research, analysis, and information gathering",
      "call_count": 1,
      "success_count": 1,
      "total_time": "24.99ms"
    }
  ]
}
```

## Development

### Adding New Specialized Agents

1. Create a new agent class in the `agents/` directory
2. Add a `@tool` wrapper in `specialized_agents.py`
3. Update the orchestrator's tool list in `demo_agent.py`
4. Update the system prompt with routing rules

### Customizing the Orchestrator

Modify the `ORCHESTRATOR_SYSTEM_PROMPT` in `demo_agent.py` to adjust routing behavior and add new tool selection rules.

## Troubleshooting

### Common Issues

- **Import errors**: Ensure all dependencies are installed with `pip install -r requirements.txt`
- **Tool not being used**: Check the orchestrator system prompt for clear routing instructions
- **AWS deployment issues**: Verify AWS credentials and permissions

### Logs

AgentCore provides detailed logging during deployment and execution. Check the console output for specific error messages and guidance.
