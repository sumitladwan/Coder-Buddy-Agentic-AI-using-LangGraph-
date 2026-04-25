import subprocess
import time
import sys
from typing import Tuple, Dict, Any
import signal
from contextlib import contextmanager
import os
import tempfile


class TimeoutException(Exception):
    """Exception raised when code execution times out"""
    pass


@contextmanager
def time_limit(seconds):
    """Context manager to set a time limit on code execution"""
    def signal_handler(signum, frame):
        raise TimeoutException("Code execution timed out")

    # Set the signal handler and an alarm
    signal.signal(signal.SIGALRM, signal_handler)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)  # Disable the alarm


class CodeExecutor:
    """Safely executes Python code in an isolated environment"""

    def __init__(self, timeout: int = 10):
        self.timeout = timeout

    def execute_python(self, code: str) -> Dict[str, Any]:
        """
        Execute Python code safely and return results
        
        Args:
            code: Python code to execute
            
        Returns:
            Dictionary with success status, output, errors, and execution time
        """
        start_time = time.time()
        
        try:
            # Create a temporary file for the code
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(code)
                temp_file = f.name

            # Execute the code in a subprocess for isolation
            result = subprocess.run(
                [sys.executable, temp_file],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )

            execution_time = time.time() - start_time
            
            # Clean up the temporary file
            os.unlink(temp_file)

            if result.returncode == 0:
                return {
                    "success": True,
                    "output": result.stdout.strip(),
                    "error": None,
                    "execution_time": execution_time
                }
            else:
                return {
                    "success": False,
                    "output": result.stdout.strip(),
                    "error": result.stderr.strip(),
                    "execution_time": execution_time
                }

        except subprocess.TimeoutExpired:
            execution_time = time.time() - start_time
            return {
                "success": False,
                "output": "",
                "error": f"Code execution timed out after {self.timeout} seconds",
                "execution_time": execution_time
            }
        except Exception as e:
            execution_time = time.time() - start_time
            return {
                "success": False,
                "output": "",
                "error": f"Execution error: {str(e)}",
                "execution_time": execution_time
            }

    def validate_syntax(self, code: str) -> Tuple[bool, str]:
        """
        Validate Python code syntax without executing it
        
        Args:
            code: Python code to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        try:
            compile(code, '<string>', 'exec')
            return True, ""
        except SyntaxError as e:
            return False, f"Syntax error at line {e.lineno}: {e.msg}"
        except Exception as e:
            return False, f"Validation error: {str(e)}"
