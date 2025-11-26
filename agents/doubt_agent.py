# agents/doubt_agent.py

"""
Doubt Agent

For now, this agent returns simple text explanations and
optionally runs Python code using CodeExecutionTool.
Later, you can plug in Gemini API here.
"""

from tools.code_exec_tool import CodeExecutionTool


class DoubtAgent:
    def __init__(self):
        self.code_tool = CodeExecutionTool()

    def answer(self, question: str, code: str | None = None) -> dict:
        """
        If 'code' is provided, run it and attach output.
        """
        response = {
            "success": True,
            "explanation": f"Here is a simple explanation for your question:\n{question}",
            "code_output": None,
        }

        if code:
            result = self.code_tool.run_python(code)
            response["code_output"] = result["output"]
            # if execution fails, reflect in success flag
            if not result.get("success", True):
                response["success"] = False

        return response
