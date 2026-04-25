import React, { useState } from 'react';
import { SolutionResponse, Step } from '../services/api';
import StepCard from './StepCard';
import CodeViewer from './CodeViewer';
import { ChevronDown, ChevronUp } from 'lucide-react';
import './SolutionViewer.css';

interface SolutionViewerProps {
  solution: SolutionResponse;
}

const SolutionViewer: React.FC<SolutionViewerProps> = ({ solution }) => {
  const [expandedStep, setExpandedStep] = useState<number | null>(null);
  const [showFinalSolution, setShowFinalSolution] = useState(true);

  const toggleStep = (stepNumber: number) => {
    setExpandedStep(expandedStep === stepNumber ? null : stepNumber);
  };

  return (
    <div className="solution-viewer">
      <div className="solution-header">
        <div className="status-badge" data-status={solution.status}>
          {solution.status === 'completed' ? '✓ Solved' : '⚠ In Progress'}
        </div>
        <h2>Solution for: {solution.problem_statement.substring(0, 50)}...</h2>
      </div>

      <div className="steps-container">
        <h3 className="steps-title">🔍 Step-by-Step Solution</h3>

        {solution.steps.map((step) => (
          <div key={step.step_number} className="step-wrapper">
            <button
              className="step-header-btn"
              onClick={() => toggleStep(step.step_number)}
            >
              <div className="step-info">
                <span className="step-number">Step {step.step_number}</span>
                <span className="step-type">{step.type}</span>
                <span className="step-description">{step.description}</span>
              </div>
              {expandedStep === step.step_number ? (
                <ChevronUp size={20} />
              ) : (
                <ChevronDown size={20} />
              )}
            </button>

            {expandedStep === step.step_number && (
              <StepCard step={step} />
            )}
          </div>
        ))}
      </div>

      {solution.final_solution && (
        <div className="final-solution-container">
          <button
            className="section-header"
            onClick={() => setShowFinalSolution(!showFinalSolution)}
          >
            <h3>💾 Final Solution</h3>
            {showFinalSolution ? (
              <ChevronUp size={24} />
            ) : (
              <ChevronDown size={24} />
            )}
          </button>

          {showFinalSolution && (
            <CodeViewer
              code={solution.final_solution}
              language="python"
              title="Complete Solution"
            />
          )}
        </div>
      )}

      {solution.final_explanation && (
        <div className="explanation-container">
          <h3>📚 Explanation</h3>
          <div className="explanation-content">
            {solution.final_explanation.split('\n').map((line, index) => (
              <p key={index}>{line}</p>
            ))}
          </div>
        </div>
      )}

      {solution.error_message && (
        <div className="error-box">
          <h3>❌ Error</h3>
          <p>{solution.error_message}</p>
        </div>
      )}
    </div>
  );
};

export default SolutionViewer;
