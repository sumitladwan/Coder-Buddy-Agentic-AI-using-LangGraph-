import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface ProblemRequest {
  problem_statement: string;
  language?: string;
  constraints?: string[];
  difficulty?: string;
}

export interface ExecutionResult {
  success: boolean;
  output: string;
  error?: string;
  execution_time: number;
}

export interface Step {
  step_number: number;
  type: string;
  description: string;
  code?: string;
  result?: ExecutionResult;
  reasoning: string;
}

export interface SolutionResponse {
  problem_id: string;
  problem_statement: string;
  status: string;
  steps: Step[];
  final_solution?: string;
  final_explanation?: string;
  error_message?: string;
  total_time?: number;
}

export const solveProblem = async (problem: ProblemRequest): Promise<SolutionResponse> => {
  const response = await apiClient.post('/solve', problem);
  return response.data;
};

export const getSolution = async (problemId: string): Promise<SolutionResponse> => {
  const response = await apiClient.get(`/solve/${problemId}`);
  return response.data;
};

export const validateCode = async (code: string) => {
  const response = await apiClient.post('/validate-code', { code });
  return response.data;
};

export const analyzeCode = async (code: string) => {
  const response = await apiClient.post('/analyze-code', { code });
  return response.data;
};

export const executeCode = async (code: string) => {
  const response = await apiClient.post('/execute-code', { code });
  return response.data;
};

export const checkHealth = async () => {
  const response = await apiClient.get('/health');
  return response.data;
};

export default apiClient;
