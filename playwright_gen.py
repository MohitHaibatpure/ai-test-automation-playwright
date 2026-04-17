def generate_playwright_script(test_cases):
    script = """
from playwright.sync_api import Page, expect

def test_generated(page):
"""

    for test in test_cases:
        script += f"\n    # {test['title']}\n"
        script += "    page.goto('https://practicetestautomation.com/practice-test-login/')\n"

        for step in test["steps"]:
            step_lower = step.lower()

            if "username" in step_lower:
                script += "    page.fill('#username', 'student')\n"
            elif "password" in step_lower:
                script += "    page.fill('#password', 'Password123')\n"
            elif "click" in step_lower or "login" in step_lower:
                script += "    page.click('#submit')\n"

        # ✅ Add assertion (VERY IMPORTANT)
        script += "    expect(page).to_have_url('https://practicetestautomation.com/logged-in-successfully/')\n"

    return script