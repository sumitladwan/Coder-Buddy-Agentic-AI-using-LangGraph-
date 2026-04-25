import React, { useState } from 'react';
import { Send } from 'lucide-react';
import './ProblemInput.css';

interface ProblemInputProps {
  onSolve: (problem: string, language: string, difficulty: string) => void;
  loading: boolean;
}

const ProblemInput: React.FC<ProblemInputProps> = ({ onSolve, loading }) => {
  const [problem, setProblem] = useState('');
  const [language, setLanguage] = useState('python');
  const [difficulty, setDifficulty] = useState('medium');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (problem.trim()) {
      onSolve(problem, language, difficulty);
    }
  };

  const handleExampleClick = (exampleProblem: string) => {
    setProblem(exampleProblem);
  };

  const examples = [
    'Write a function to reverse a string',
    'Find the longest palindromic substring in a string',
    'Implement binary search',
    'Write a function to find duplicate elements in an array',
  ];

  return (
    <div className="problem-input-container">
      <div className="input-card">
        <h2>💡 Describe Your Problem</h2>

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label htmlFor="language">Programming Language</label>
            <select
              id="language"
              value={language}
              onChange={(e) => setLanguage(e.target.value)}
              disabled={loading}
            >
              <option value="python">Python</option>
              <option value="javascript">JavaScript</option>
              <option value="typescript">TypeScript</option>
              <option value="java">Java</option>
              <option value="cpp">C++</option>
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="difficulty">Difficulty Level</label>
            <select
              id="difficulty"
              value={difficulty}
              onChange={(e) => setDifficulty(e.target.value)}
              disabled={loading}
            >
              <option value="easy">Easy</option>
              <option value="medium">Medium</option>
              <option value="hard">Hard</option>
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="problem">Problem Statement</label>
            <textarea
              id="problem"
              value={problem}
              onChange={(e) => setProblem(e.target.value)}
              placeholder="Describe the programming problem you want to solve..."
              rows={8}
              disabled={loading}
              className="problem-textarea"
            />
          </div>

          <button
            type="submit"
            disabled={loading || !problem.trim()}
            className="btn-submit"
          >
            <Send size={18} />
            <span>Solve Problem</span>
          </button>
        </form>

        <div className="examples-section">
          <p className="examples-title">📚 Try an Example:</p>
          <div className="examples-grid">
            {examples.map((example, index) => (
              <button
                key={index}
                onClick={() => handleExampleClick(example)}
                className="example-btn"
                disabled={loading}
              >
                {example}
              </button>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default ProblemInput;
