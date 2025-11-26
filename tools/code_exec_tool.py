"""
Code Execution Tool

Executes small Python code snippets in a controlled way.
Used mainly by DoubtAgent for simple demos.

NOTE: This is a simple educational example.
Do NOT run untrusted code in production like this.
"""

import io
import contextlib


class CodeExecutionTool:
    def run_python(self, code: str) -> dict:
        """
        Executes a small piece of Python code and returns output or error.
        """
        output_buffer = io.StringIO()

        try:
            with contextlib.redirect_stdout(output_buffer):
                # Create a limited local namespace
                local_vars = {}
                exec(code, {}, local_vars)

            output = output_buffer.getvalue()
            return {
                "success": True,
                "output": output.strip() or "Code executed successfully."
            }
        except Exception as e:
            return {
                "success": False,
                "output": f"Error while executing code: {e}"
            }
