import streamlit as st
from ai_generator import generate_test_cases
from playwright_gen import generate_playwright_script
from runner import run_tests
import os

st.title("🤖 AI Test Case Generator + Playwright")

scenario = st.text_area("Enter Test Scenario")

if st.button("Generate Test Cases"):
    test_cases = generate_test_cases(scenario)

    for tc in test_cases:
        st.write(f"### {tc['title']}")
        for step in tc["steps"]:
            st.write(f"- {step}")
        st.write(f"Expected: {tc['expected']}")

    script = generate_playwright_script(test_cases)

    os.makedirs("tests", exist_ok=True)
    with open("tests/generated_test.py", "w") as f:
        f.write(script)

    st.code(script, language="python")

# ✅ THIS IS WHERE YOU ADD
if st.button("Run Tests"):
    output = run_tests()

    st.subheader("Execution Result")

    if "failed" in output.lower():
        st.error("❌ Some Tests Failed")
    else:
        st.success("✅ All Tests Passed")

    st.code(output)