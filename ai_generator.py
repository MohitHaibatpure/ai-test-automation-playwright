def generate_test_cases(scenario):
    # Basic AI logic (can replace with HuggingFace later)
    
    test_cases = []

    scenario = scenario.lower()

    if "login" in scenario:
        test_cases.append({
            "title": "Valid Login",
            "steps": [
                "Open login page",
                "Enter valid username",
                "Enter valid password",
                "Click login"
            ],
            "expected": "User is redirected to dashboard"
        })

        test_cases.append({
            "title": "Invalid Login",
            "steps": [
                "Open login page",
                "Enter wrong username",
                "Enter wrong password",
                "Click login"
            ],
            "expected": "Error message displayed"
        })

    else:
        test_cases.append({
            "title": "Generic Test",
            "steps": ["Execute scenario"],
            "expected": "Expected result"
        })

    return test_cases