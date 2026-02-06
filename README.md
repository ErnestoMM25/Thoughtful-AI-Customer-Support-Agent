# Thoughtful AI Customer Support Agent 🤖

This is a simple Streamlit-based customer support AI agent that answers common questions about Thoughtful AI using predefined hardcoded responses.

If the question does not match the predefined dataset, the agent falls back to a generic response.

---

## Features

- Chat-style UI using Streamlit
- Hardcoded FAQ dataset
- Similarity matching using `difflib.SequenceMatcher`
- Fallback response when no match is found
- Error handling for unexpected inputs

---

## Setup Instructions

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
streamlit run app.py
```

---

## Example Questions

- What does the eligibility verification agent (EVA) do?
- What does the claims processing agent (CAM) do?
- How does the payment posting agent (PHIL) work?
- Tell me about Thoughtful AI's Agents.
- What are the benefits of using Thoughtful AI's agents?
