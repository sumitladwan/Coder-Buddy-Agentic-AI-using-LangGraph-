import json
import uuid
from typing import Any, Dict, List, Optional
from datetime import datetime
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, SystemMessage
import re

from tools.code_executor import CodeExecutor
from tools.code_analyzer import CodeAnalyzer
from models.schemas import Step, StepType, ExecutionResult, ProblemRequest, SolutionResponse
from config import OLLAMA_BASE_URL, OLLAMA_MODEL


class CoderBuddyAgent:
    """
    LangGraph-based agent for solving coding problems through multi-step reasoning
    Uses Ollama for local LLM inference (no API costs!)
    """

    def __init__(self, base_url: str = OLLAMA_BASE_URL, model: str = OLLAMA_MODEL):
        self.llm = Ollama(
            base_url=base_url,
            model=model,
            temperature=0.7
        )
        self.code_executor = CodeExecutor(timeout=10)
        self.code_analyzer = CodeAnalyzer()
        self.conversation_history: List[BaseMessage] = []

    def _get_response_text(self, response: Any) -> str:
        """Extract text from LLM response (handles both string and object responses)"""
        if isinstance(response, str):
            return response
        elif hasattr(response, 'content'):
            return response.content
        else:
            return str(response)

    def solve_problem(self, problem_request: ProblemRequest) -> SolutionResponse:
        """
        Solve a programming problem through multi-step reasoning
        """
        problem_id = str(uuid.uuid4())
        solution = SolutionResponse(
            problem_id=problem_id,
            problem_statement=problem_request.problem_statement,
            status="in_progress",
            steps=[]
        )

        try:
            # Step 1: Analyze the problem
            solution.steps.append(
                self._analyze_problem(problem_request)
            )

            # Step 2: Break down the problem
            solution.steps.append(
                self._break_down_problem(problem_request)
            )

            # Step 3: Generate initial solution
            solution.steps.append(
                self._generate_solution(problem_request)
            )

            # Step 4: Execute and debug
            solution.steps.append(
                self._execute_and_debug(problem_request, solution.steps[2].code)
            )

            # Step 5: Refine if needed
            if solution.steps[-1].result and not solution.steps[-1].result.success:
                solution.steps.append(
                    self._refine_solution(problem_request, solution.steps)
                )

            # Step 6: Generate explanation
            solution.steps.append(
                self._generate_explanation(solution.steps)
            )

            # Extract final solution and explanation
            code_steps = [s for s in solution.steps if s.type == StepType.CODE_GENERATION]
            if code_steps:
                solution.final_solution = code_steps[-1].code

            explanation_steps = [s for s in solution.steps if s.type == StepType.REFINEMENT]
            if explanation_steps:
                solution.final_explanation = explanation_steps[-1].reasoning
            else:
                solution.final_explanation = solution.steps[-1].reasoning if solution.steps else ""

            solution.status = "completed"

        except Exception as e:
            solution.status = "failed"
            solution.error_message = str(e)

        return solution

    def _analyze_problem(self, problem_request: ProblemRequest) -> Step:
        """Step 1: Analyze the problem"""
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert programmer analyzing coding problems. "
                      "Break down the problem into key requirements and identify the core challenge."),
            ("human", "Problem: {problem}\n\n"
                     "Language: {language}\n\n"
                     "Please analyze this problem and identify:\n"
                     "1. Key requirements\n"
                     "2. Core challenge\n"
                     "3. Data structures likely needed\n"
                     "4. Edge cases to consider")
        ])
        
        messages = prompt.format_messages(
            problem=problem_request.problem_statement,
            language=problem_request.language
        )

        response = self.llm.invoke(messages)
        response_text = self._get_response_text(response)
        
        self.conversation_history.extend(messages)
        self.conversation_history.append(response)

        return Step(
            step_number=1,
            type=StepType.ANALYSIS,
            description="Problem Analysis",
            reasoning=response_text
        )

    def _break_down_problem(self, problem_request: ProblemRequest) -> Step:
        """Step 2: Break down the problem"""
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert at breaking down complex problems into manageable steps. "
                      "Create a clear algorithm or approach to solve this problem."),
            ("human", "Based on the analysis:\n{analysis}\n\n"
                     "Please provide a step-by-step approach to solve this problem:\n"
                     "Format each step clearly and explain the logic.")
        ])

        analysis_text = problem_request.problem_statement
        messages = prompt.format_messages(analysis=analysis_text)

        response = self.llm.invoke(messages)
        response_text = self._get_response_text(response)
        
        self.conversation_history.extend(messages)
        self.conversation_history.append(response)

        return Step(
            step_number=2,
            type=StepType.ANALYSIS,
            description="Problem Breakdown",
            reasoning=response_text
        )

    def _generate_solution(self, problem_request: ProblemRequest) -> Step:
        """Step 3: Generate code solution"""
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert programmer. Generate clean, efficient, and well-commented code. "
                      "Only output the code wrapped in ```{language}\n...\n``` blocks."),
            ("human", "Problem: {problem}\n\n"
                     "Language: {language}\n\n"
                     "Generate a complete, working solution. Make sure to:\n"
                     "1. Include necessary imports\n"
                     "2. Add comments explaining the logic\n"
                     "3. Handle edge cases\n"
                     "4. Make the code efficient")
        ])

        messages = prompt.format_messages(
            problem=problem_request.problem_statement,
            language=problem_request.language
        )

        response = self.llm.invoke(messages)
        response_text = self._get_response_text(response)
        
        self.conversation_history.extend(messages)
        self.conversation_history.append(response)

        # Extract code from response
        code = self._extract_code(response_text, problem_request.language)

        return Step(
            step_number=3,
            type=StepType.CODE_GENERATION,
            description="Initial Solution Generation",
            code=code,
            reasoning=response_text
        )

    def _execute_and_debug(self, problem_request: ProblemRequest, code: str) -> Step:
        """Step 4: Execute and debug the code"""
        execution_result = self.code_executor.execute_python(code)
        
        analysis = self.code_analyzer.analyze_code(code)

        return Step(
            step_number=4,
            type=StepType.EXECUTION,
            description="Code Execution & Testing",
            code=code,
            result=ExecutionResult(**execution_result),
            reasoning=f"Execution result: {'Success' if execution_result['success'] else 'Failed'}\n"
                     f"Analysis: {json.dumps(analysis, indent=2)}"
        )

    def _refine_solution(self, problem_request: ProblemRequest, steps: List[Step]) -> Step:
        """Step 5: Refine the solution if it failed"""
        failed_step = steps[-1]
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert debugger. Fix the code based on the error and improve it."),
            ("human", "Problem: {problem}\n\n"
                     "Current Code:\n```\n{code}\n```\n\n"
                     "Error: {error}\n\n"
                     "Please fix the code and provide the corrected version.")
        ])

        messages = prompt.format_messages(
            problem=problem_request.problem_statement,
            code=failed_step.code or "",
            error=failed_step.result.error if failed_step.result else "Unknown error"
        )

        response = self.llm.invoke(messages)
        response_text = self._get_response_text(response)
        
        self.conversation_history.extend(messages)
        self.conversation_history.append(response)

        refined_code = self._extract_code(response_text, problem_request.language)
        execution_result = self.code_executor.execute_python(refined_code)

        return Step(
            step_number=5,
            type=StepType.REFINEMENT,
            description="Solution Refinement",
            code=refined_code,
            result=ExecutionResult(**execution_result),
            reasoning=response_text
        )

    def _generate_explanation(self, steps: List[Step]) -> Step:
        """Step 6: Generate explanation"""
        code_step = next((s for s in steps if s.type == StepType.CODE_GENERATION or s.type == StepType.REFINEMENT and s.code), None)
        code = code_step.code if code_step else ""

        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an excellent teacher. Explain the solution clearly and concisely."),
            ("human", "Code:\n```\n{code}\n```\n\n"
                     "Please provide a clear explanation of:\n"
                     "1. How the algorithm works\n"
                     "2. Time and space complexity\n"
                     "3. Key insights\n"
                     "4. Edge cases handled")
        ])

        messages = prompt.format_messages(code=code)

        response = self.llm.invoke(messages)
        response_text = self._get_response_text(response)
        
        self.conversation_history.extend(messages)
        self.conversation_history.append(response)

        return Step(
            step_number=6,
            type=StepType.ANALYSIS,
            description="Solution Explanation",
            reasoning=response_text
        )

    def _extract_code(self, text: str, language: str) -> str:
        """Extract code from markdown code blocks"""
        pattern = f"```{language}(.*?)```"
        match = re.search(pattern, text, re.DOTALL)
        if match:
            return match.group(1).strip()
        
        # Fallback: look for any code block
        pattern = r"```(.*?)```"
        match = re.search(pattern, text, re.DOTALL)
        if match:
            return match.group(1).strip()
        
        return text
