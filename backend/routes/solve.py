from fastapi import APIRouter, BackgroundTasks, HTTPException
from typing import Optional
import asyncio
import uuid

from models.schemas import ProblemRequest, SolutionResponse, StreamingStep
from agents.code_agent import CoderBuddyAgent
from config import OLLAMA_BASE_URL, OLLAMA_MODEL

# Store for tracking solutions
solutions_store = {}
agent = None


router = APIRouter(prefix="/api/v1", tags=["solver"])


def initialize_agent():
    """Initialize the agent with Ollama"""
    global agent
    if agent is None:
        agent = CoderBuddyAgent(base_url=OLLAMA_BASE_URL, model=OLLAMA_MODEL)
    return agent


@router.on_event("startup")
async def startup():
    """Initialize agent on startup"""
    initialize_agent()


@router.post("/solve", response_model=SolutionResponse)
async def solve_problem(problem: ProblemRequest, background_tasks: BackgroundTasks):
    """
    Solve a programming problem
    
    Args:
        problem: ProblemRequest containing the problem statement
        
    Returns:
        SolutionResponse with steps and final solution
    """
    try:
        agent_instance = initialize_agent()
        solution = agent_instance.solve_problem(problem)
        
        # Store solution for later retrieval
        solutions_store[solution.problem_id] = solution
        
        return solution
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/solve/{problem_id}", response_model=SolutionResponse)
async def get_solution(problem_id: str):
    """
    Get a previously solved problem
    
    Args:
        problem_id: ID of the problem
        
    Returns:
        SolutionResponse
    """
    if problem_id not in solutions_store:
        raise HTTPException(status_code=404, detail="Problem not found")
    
    return solutions_store[problem_id]


@router.post("/validate-code")
async def validate_code(code: str):
    """
    Validate Python code syntax
    
    Args:
        code: Python code to validate
        
    Returns:
        Validation result
    """
    try:
        agent_instance = initialize_agent()
        is_valid, error = agent_instance.code_executor.validate_syntax(code)
        
        return {
            "valid": is_valid,
            "error": error
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze-code")
async def analyze_code(code: str):
    """
    Analyze Python code
    
    Args:
        code: Python code to analyze
        
    Returns:
        Code analysis
    """
    try:
        agent_instance = initialize_agent()
        analysis = agent_instance.code_analyzer.analyze_code(code)
        suggestions = agent_instance.code_analyzer.suggest_improvements(code)
        
        return {
            "analysis": analysis,
            "suggestions": suggestions
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/execute-code")
async def execute_code(code: str):
    """
    Execute Python code safely
    
    Args:
        code: Python code to execute
        
    Returns:
        Execution result
    """
    try:
        agent_instance = initialize_agent()
        result = agent_instance.code_executor.execute_python(code)
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "agent_initialized": agent is not None
    }
