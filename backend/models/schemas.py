from pydantic import BaseModel
from typing import Optional, List, Any
from enum import Enum


class ProblemSeverity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class StepType(str, Enum):
    ANALYSIS = "analysis"
    CODE_GENERATION = "code_generation"
    EXECUTION = "execution"
    DEBUGGING = "debugging"
    REFINEMENT = "refinement"


class ExecutionResult(BaseModel):
    success: bool
    output: str
    error: Optional[str] = None
    execution_time: float


class Step(BaseModel):
    step_number: int
    type: StepType
    description: str
    code: Optional[str] = None
    result: Optional[ExecutionResult] = None
    reasoning: str


class ProblemRequest(BaseModel):
    problem_statement: str
    language: str = "python"
    constraints: Optional[List[str]] = None
    difficulty: str = "medium"


class SolutionResponse(BaseModel):
    problem_id: str
    problem_statement: str
    status: str  # "pending", "in_progress", "completed", "failed"
    steps: List[Step] = []
    final_solution: Optional[str] = None
    final_explanation: Optional[str] = None
    error_message: Optional[str] = None
    total_time: Optional[float] = None


class StreamingStep(BaseModel):
    event_type: str  # "step_started", "step_completed", "progress"
    step: Optional[Step] = None
    progress: Optional[str] = None
