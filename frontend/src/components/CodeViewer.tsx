import React, { useState } from 'react';
import { Copy, CheckCircle } from 'lucide-react';
import './CodeViewer.css';

interface CodeViewerProps {
  code: string;
  language?: string;
  title?: string;
}

const CodeViewer: React.FC<CodeViewerProps> = ({ code, language = 'python', title = 'Code' }) => {
  const [copied, setCopied] = useState(false);

  const handleCopy = () => {
    navigator.clipboard.writeText(code);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const lines = code.split('\n');

  return (
    <div className="code-viewer">
      <div className="code-header">
        <span className="code-title">{title}</span>
        <span className="code-language">{language}</span>
        <button
          className="copy-btn"
          onClick={handleCopy}
          title="Copy to clipboard"
        >
          {copied ? (
            <>
              <CheckCircle size={16} />
              Copied!
            </>
          ) : (
            <>
              <Copy size={16} />
              Copy
            </>
          )}
        </button>
      </div>
      <pre className="code-content">
        <code>
          {lines.map((line, index) => (
            <div key={index} className="code-line">
              <span className="line-number">{index + 1}</span>
              <span className="line-content">{line || ' '}</span>
            </div>
          ))}
        </code>
      </pre>
    </div>
  );
};

export default CodeViewer;
