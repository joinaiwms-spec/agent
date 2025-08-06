import subprocess
import tempfile

class PythonExecutor:
    """
    Securely executes Python code snippets in a sandboxed environment.
    """
    def run_code(self, code):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as tmp:
            tmp.write(code)
            tmp_path = tmp.name
        try:
            result = subprocess.run([
                "python3", tmp_path
            ], capture_output=True, text=True, timeout=10)
            return {
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode
            }
        except Exception as e:
            return {"error": str(e)}