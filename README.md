# Coder Buddy - AI-Powered Coding Assistant

An advanced AI-powered coding assistant that uses LangGraph for multi-step reasoning to solve programming problems. This full-stack application features a modern web interface and a sophisticated backend that breaks down problems, generates code, and iteratively debugs solutions.

**🚀 Now with Ollama - Run locally with NO API costs!**

## 🎯 Features

- **Agentic AI Workflow**: Uses LangGraph for multi-step reasoning and problem-solving
- **Problem Analysis**: Intelligent problem breakdown and requirement extraction
- **Code Generation**: Generates clean, efficient solutions with comments
- **Execution & Testing**: Safely executes code and validates outputs
- **Iterative Debugging**: Automatically identifies and fixes errors
- **Step-by-Step Solutions**: Shows the complete problem-solving process
- **Code Analysis**: Provides complexity metrics and optimization suggestions
- **Modern Web Interface**: React-based UI with real-time solution updates

## 🏗️ Project Structure

```
coder_buddy/
├── backend/                    # Python FastAPI backend
│   ├── main.py                # FastAPI application entry point
│   ├── config.py              # Configuration and environment variables
│   ├── requirements.txt        # Python dependencies
│   ├── .env                   # Environment variables (create from .env.example)
│   ├── agents/
│   │   └── code_agent.py      # LangGraph-based coding agent
│   ├── tools/
│   │   ├── code_executor.py   # Safe code execution environment
│   │   └── code_analyzer.py   # Code analysis and optimization
│   ├── routes/
│   │   └── solve.py           # API endpoints
│   └── models/
│       └── schemas.py         # Pydantic data models
│
└── frontend/                   # React TypeScript frontend
    ├── src/
    │   ├── App.tsx            # Main React component
    │   ├── main.tsx           # Entry point
    │   ├── services/
    │   │   └── api.ts         # API client
    │   └── components/
    │       ├── ProblemInput.tsx
    │       ├── SolutionViewer.tsx
    │       ├── StepCard.tsx
    │       ├── CodeViewer.tsx
    │       └── LoadingSpinner.tsx
    ├── index.html             # HTML template
    ├── package.json
    ├── vite.config.ts
    └── tsconfig.json
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Node.js 16+
- **Ollama** (local LLM - download from https://ollama.ai/)

### Ollama Setup

1. **Install Ollama**: https://ollama.ai/
2. **Pull a model**:
```bash
ollama pull mistral
# Or try: llama2, neural-chat, codellama, etc.
```
3. **Start Ollama** (usually runs as background service)
4. **Verify it's running**: http://localhost:11434

### Backend Setup

1. **Install Python dependencies**:
```bash
cd backend
pip install -r requirements.txt
```

2. **No API key needed!**
   - Backend is preconfigured for Ollama at `http://localhost:11434`
   - Just make sure Ollama is running

3. **Run the backend server**:
```bash
python main.py
```
The API will be available at `http://localhost:8000`

Access the API documentation at `http://localhost:8000/docs`

### Frontend Setup

1. **Install Node dependencies**:
```bash
cd frontend
npm install
```

2. **Start development server**:
```bash
npm run dev
```
The app will be available at `http://localhost:5173`

## 🔌 API Endpoints

### Core Endpoints

#### Solve a Programming Problem
```
POST /api/v1/solve
Content-Type: application/json

{
  "problem_statement": "Write a function to reverse a string",
  "language": "python",
  "difficulty": "easy"
}
```

**Response**:
```json
{
  "problem_id": "uuid",
  "problem_statement": "...",
  "status": "completed",
  "steps": [
    {
      "step_number": 1,
      "type": "analysis",
      "description": "Problem Analysis",
      "reasoning": "..."
    },
    ...
  ],
  "final_solution": "def reverse_string(s):\n    return s[::-1]",
  "final_explanation": "..."
}
```

#### Get Solution
```
GET /api/v1/solve/{problem_id}
```

#### Validate Code
```
POST /api/v1/validate-code
{
  "code": "print('hello')"
}
```

#### Analyze Code
```
POST /api/v1/analyze-code
{
  "code": "def add(a, b):\n    return a + b"
}
```

#### Execute Code
```
POST /api/v1/execute-code
{
  "code": "print('hello world')"
}
```

#### Health Check
```
GET /api/v1/health
```

## 🤖 How It Works

### Multi-Step Problem-Solving Workflow

1. **Step 1: Problem Analysis**
   - Breaks down the problem into key requirements
   - Identifies core challenges and edge cases
   - Determines necessary data structures

2. **Step 2: Problem Breakdown**
   - Creates a detailed step-by-step approach
   - Outlines the algorithm to be used
   - Plans for optimization

3. **Step 3: Code Generation**
   - Generates clean, well-commented code
   - Includes necessary imports and error handling
   - Addresses edge cases

4. **Step 4: Execution & Testing**
   - Executes the code safely
   - Provides execution metrics
   - Analyzes code complexity

5. **Step 5: Refinement (if needed)**
   - Debugs any errors found
   - Optimizes the solution
   - Improves code quality

6. **Step 6: Explanation**
   - Provides a detailed explanation
   - Covers time and space complexity
   - Discusses key insights

## 🛠️ Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **LangGraph**: Agentic AI framework for multi-step reasoning
- **LangChain**: LLM orchestration library
- **Ollama**: Local LLM inference (no API costs!)
- **Pydantic**: Data validation and serialization

### Frontend
- **React 18**: UI framework
- **TypeScript**: Type-safe JavaScript
- **Vite**: Build tool and dev server
- **Axios**: HTTP client
- **Lucide React**: Icon library

## 📦 Environment Variables

### Backend (.env)
```
# Ollama Configuration (Local LLM - No API Key!)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=mistral  # or llama2, neural-chat, codellama, etc.

# Server Configuration
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:5173

# Code Execution
MAX_EXECUTION_TIME=10
SANDBOX_ENABLED=true
```

## 🔒 Security

- Code is executed in isolated subprocesses with timeout limits
- No file system access from executed code
- Input validation on all API endpoints
- CORS protection enabled
- Environment variables keep sensitive keys secure

## 🚧 Future Enhancements

- [ ] Support for more programming languages (JavaScript, Java, C++)
- [ ] Code optimization suggestions
- [ ] Problem difficulty prediction
- [ ] Solution sharing and collaboration
- [ ] Progress tracking and history
- [ ] AI chat for follow-up questions
- [ ] Code testing with custom test cases
- [ ] Performance profiling and optimization metrics

## 📝 Example Usage

1. Open the web app at `http://localhost:5173`
2. Enter a programming problem (e.g., "Write a function to find the longest palindromic substring")
3. Select the programming language (Python, JavaScript, etc.)
4. Choose difficulty level
5. Click "Solve Problem"
6. Watch the AI break down the problem and generate a solution
7. Review each step, code, and execution results
8. Copy the final solution or ask for clarification

## 🐛 Troubleshooting

### Backend won't start
- Ensure Python 3.8+ is installed
- Check that OPENAI_API_KEY is set in .env
- Verify all requirements are installed: `pip install -r requirements.txt`

### Frontend won't connect to backend
- Ensure backend is running on port 8000
- Check browser console for CORS errors
- Verify the API URL in `frontend/src/services/api.ts`

### Code execution errors
- Check the error message in the "Execution Result" section
- Ensure the Python syntax is valid
- Check for timeout issues (default is 10 seconds)

## 📄 License

MIT License - feel free to use this project for personal or commercial purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit pull requests for any improvements.

## 📧 Support

For issues or questions, please open an issue on the GitHub repository.

---

**Built with ❤️ using LangGraph, FastAPI, and React**
