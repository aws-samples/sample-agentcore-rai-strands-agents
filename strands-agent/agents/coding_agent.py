"""
Coding Agent - A specialized strands agent for code analysis and development tasks
"""
from strands import Agent
from strands.models import BedrockModel
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guardrail_utils import get_guardrail_id


class CodingAgent:
    """A specialized agent for coding and development tasks"""
    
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
            name="Coding Assistant",
            description="I am a coding assistant that can help you analyze code, review implementations, suggest improvements, and assist with development tasks.",
            model=model
        )
    
    def analyze_code(self, code: str, language: str = "python") -> str:
        """
        Analyze code for quality, bugs, and improvements
        
        Args:
            code: The code to analyze
            language: Programming language of the code
        
        Returns:
            Code analysis and suggestions
        """
        prompt = f"""
        Analyze the following {language} code for:
        1. Code quality and best practices
        2. Potential bugs or issues
        3. Performance improvements
        4. Security considerations
        5. Readability and maintainability
        
        Code:
        ```{language}
        {code}
        ```
        """
        result = self.agent(prompt)
        return result.message
    
    def review_pull_request(self, diff: str, description: str = "") -> str:
        """
        Review a pull request diff
        
        Args:
            diff: The git diff to review
            description: Optional PR description
        
        Returns:
            Pull request review with feedback
        """
        prompt = f"""
        Review this pull request:
        
        Description: {description}
        
        Diff:
        ```
        {diff}
        ```
        
        Provide feedback on:
        1. Code changes and their impact
        2. Potential issues or bugs
        3. Suggestions for improvement
        4. Overall assessment
        """
        result = self.agent(prompt)
        return result.message
    
    def suggest_refactoring(self, code: str, language: str = "python") -> str:
        """
        Suggest refactoring improvements for code
        
        Args:
            code: The code to refactor
            language: Programming language
        
        Returns:
            Refactoring suggestions and improved code
        """
        prompt = f"""
        Suggest refactoring improvements for this {language} code:
        
        ```{language}
        {code}
        ```
        
        Provide:
        1. Specific refactoring suggestions
        2. Improved version of the code
        3. Explanation of benefits
        """
        result = self.agent(prompt)
        return result.message
    
    def explain_code(self, code: str, language: str = "python") -> str:
        """
        Explain what a piece of code does
        
        Args:
            code: The code to explain
            language: Programming language
        
        Returns:
            Detailed explanation of the code
        """
        prompt = f"""
        Explain what this {language} code does:
        
        ```{language}
        {code}
        ```
        
        Provide:
        1. High-level overview
        2. Step-by-step breakdown
        3. Key concepts and patterns used
        """
        result = self.agent(prompt)
        return result.message
    
    def __call__(self, message: str) -> str:
        """Allow the agent to be called directly"""
        result = self.agent(message)
        return result.message
