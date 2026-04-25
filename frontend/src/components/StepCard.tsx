import React from 'react';
import { Step } from '../services/api';
import CodeViewer from './CodeViewer';
import { CheckCircle, AlertCircle, Clock } from 'lucide-react';
import './StepCard.css';

interface StepCardProps {
  step: Step;
}

const StepCard: React.FC<StepCardProps> = ({ step }) => {
  return (
    <div className="step-card">
      <div className="step-reasoning">
        <h4>Reasoning:</h4>
        <p>{step.reasoning}</p>
      </div>

      {step.code && (
        <CodeViewer
          code={step.code}
          language="python"
          title="Code"
        />
      )}

      {step.result && (
        <div className="execution-result">
          <div className={`result-status ${step.result.success ? 'success' : 'error'}`}>
            {step.result.success ? (
              <>
                <CheckCircle size={18} />
                <span>Execution Successful</span>
              </>
            ) : (
              <>
                <AlertCircle size={18} />
                <span>Execution Failed</span>
              </>
            )}
          </div>

          {step.result.output && (
            <div className="result-output">
              <h4>Output:</h4>
              <pre>{step.result.output}</pre>
            </div>
          )}

          {step.result.error && (
            <div className="result-error">
              <h4>Error:</h4>
              <pre>{step.result.error}</pre>
            </div>
          )}

          <div className="result-time">
            <Clock size={16} />
            <span>Execution Time: {step.result.execution_time.toFixed(3)}s</span>
          </div>
        </div>
      )}
    </div>
  );
};

export default StepCard;
