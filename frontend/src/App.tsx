import React, { useState } from 'react';
import { solveProblem } from './services/api';
import ProblemInput from './components/ProblemInput';
import SolutionViewer from './components/SolutionViewer';
import LoadingSpinner from './components/LoadingSpinner';
import { SolutionResponse } from './services/api';
import './App.css';

function App() {
  const [solution, setSolution] = useState<SolutionResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSolve = async (problem: string, language: string, difficulty: string) => {
    setLoading(true);
    setError(null);
    setSolution(null);

    try {
      const result = await solveProblem({
        problem_statement: problem,
        language,
        difficulty,
      });
      setSolution(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred while solving the problem');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="container">
          <h1>🤖 Coder Buddy</h1>
          <p>AI-Powered Coding Assistant using LangGraph</p>
        </div>
      </header>

      <main className="app-main">
        <div className="container">
          {!solution || error ? (
            <div className="input-section">
              <ProblemInput onSolve={handleSolve} loading={loading} />
              {error && <div className="error-message">{error}</div>}
            </div>
          ) : (
            <div className="solution-section">
              <button
                className="btn-back"
                onClick={() => setSolution(null)}
              >
                ← Back to New Problem
              </button>
              <SolutionViewer solution={solution} />
            </div>
          )}

          {loading && (
            <div className="loading-overlay">
              <LoadingSpinner />
              <p>Solving your problem...</p>
            </div>
          )}
        </div>
      </main>

      <footer className="app-footer">
        <div className="container">
          <p>&copy; 2024 Coder Buddy. Built with LangGraph & React.</p>
        </div>
      </footer>
    </div>
  );
}

export default App;
