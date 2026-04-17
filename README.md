# Automated Test Case Generator & Playwright Automation Framework

## 📌 Overview
This project is an automated testing tool that converts natural language test scenarios into structured test cases and executes them using Playwright.

It provides an end-to-end pipeline from scenario → test case → automation script → execution, reducing manual QA effort and improving testing efficiency.

---

## 🚀 Features
- Convert natural language scenarios into structured test cases  
- Automatically generate Playwright automation scripts  
- Execute tests using pytest-playwright  
- Display real-time execution results and logs  
- Interactive UI using Streamlit  
- Supports positive and negative test case generation  

---

## 🏗️ Architecture

User Input (Streamlit UI)  
        ↓  
Test Case Generator (Rule-based logic)  
        ↓  
Playwright Script Generator  
        ↓  
Pytest Execution Engine  
        ↓  
Result Display (Pass/Fail + Logs)  

---

## 🛠️ Tech Stack

Languages:
- Python  

Automation & Testing:
- Playwright  
- Pytest  
- pytest-playwright  

Frontend/UI:
- Streamlit  

Concepts:
- Test Case Design  
- UI Automation Testing  
- End-to-End Testing  

---

## 📂 Project Structure

ai_test_automation/
│
├── app.py                  
├── ai_generator.py         
├── playwright_gen.py       
├── runner.py               
├── tests/
│   └── generated_test.py   
├── requirements.txt
└── README.md

---

## ▶️ How to Run

1. Clone the repository
git clone https://github.com/MohitHaibatpure/ai-test-automation-playwright.git  
cd ai-test-automation-playwright  

2. Install dependencies
pip install -r requirements.txt  
playwright install  

3. Run the application
streamlit run app.py  

---

## 🧪 Example Workflow

1. Enter a scenario:
User login functionality  

2. Generate test cases  
3. Automatically generate Playwright script  
4. Execute tests  
5. View results (Pass/Fail + logs)  

---

## 📊 Sample Output

1 passed in 2.3s  

---

## 💡 Future Enhancements
- Integration with AI/LLMs (HuggingFace / OpenAI)  
- Dynamic selector detection  
- Test report export (PDF/JSON)  
- CI/CD integration  
- Multi-page workflow automation  

---

## 🎯 Use Cases
- QA automation engineers  
- Rapid test case generation  
- UI testing pipelines  
- Learning automation frameworks  

---

## 👤 Author
Mohit Haibatpure  

---

## ⭐ If you like this project
Give it a star ⭐ on GitHub!
