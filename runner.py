import subprocess

def run_tests():
    result = subprocess.run(
        ["pytest", "tests/generated_test.py", "-v", "--headed"],
        capture_output=True,
        text=True
    )
    return result.stdout