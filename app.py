import streamlit as st
from difflib import SequenceMatcher

# ---------------------------
# Hardcoded Thoughtful AI FAQ
# ---------------------------
FAQ_DATA = [
    {
        "question": "What does the eligibility verification agent (EVA) do?",
        "answer": "EVA automates the process of verifying a patient’s eligibility and benefits information in real-time, eliminating manual data entry errors and reducing claim rejections."
    },
    {
        "question": "What does the claims processing agent (CAM) do?",
        "answer": "CAM streamlines the submission and management of claims, improving accuracy, reducing manual intervention, and accelerating reimbursements."
    },
    {
        "question": "How does the payment posting agent (PHIL) work?",
        "answer": "PHIL automates the posting of payments to patient accounts, ensuring fast, accurate reconciliation of payments and reducing administrative burden."
    },
    {
        "question": "Tell me about Thoughtful AI's Agents.",
        "answer": "Thoughtful AI provides a suite of AI-powered automation agents designed to streamline healthcare processes. These include Eligibility Verification (EVA), Claims Processing (CAM), and Payment Posting (PHIL), among others."
    },
    {
        "question": "What are the benefits of using Thoughtful AI's agents?",
        "answer": "Using Thoughtful AI's Agents can significantly reduce administrative costs, improve operational efficiency, and reduce errors in critical processes like claims management and payment posting."
    }
]

SIMILARITY_THRESHOLD = 0.6


def similarity(a: str, b: str) -> float:
    \"\"\"Return similarity score between 2 strings.\"\"\"
    return SequenceMatcher(None, a.lower().strip(), b.lower().strip()).ratio()


def find_best_match(user_input: str):
    \"\"\"Find the best FAQ match for the user's input.\"\"\"
    best_score = 0
    best_answer = None
    best_question = None

    for item in FAQ_DATA:
        score = similarity(user_input, item["question"])
        if score > best_score:
            best_score = score
            best_answer = item["answer"]
            best_question = item["question"]

    return best_score, best_question, best_answer


def fallback_response(user_input: str) -> str:
    \"\"\"Fallback response for unknown questions.\"\"\"
    return (
        "Thanks for your question! 😊\\n\\n"
        "I don’t have a specific predefined answer for that yet, but Thoughtful AI focuses on "
        "building automation agents that streamline healthcare administrative workflows like "
        "eligibility verification, claims processing, and payment posting.\\n\\n"
        "If you want, try asking about EVA, CAM, PHIL, or the benefits of Thoughtful AI agents."
    )


# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="Thoughtful AI Support Agent", page_icon="🤖")

st.title("🤖 Thoughtful AI Customer Support Agent")
st.write("Ask me questions about Thoughtful AI’s automation agents!")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I’m the Thoughtful AI Support Agent. How can I help you today?"}
    ]

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box
user_input = st.chat_input("Type your question here...")

if user_input:
    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Process response
    try:
        score, matched_question, matched_answer = find_best_match(user_input)

        if matched_answer and score >= SIMILARITY_THRESHOLD:
            response = (
                f"✅ **Best match found:** *{matched_question}*\\n\\n"
                f"**Answer:** {matched_answer}"
            )
        else:
            response = fallback_response(user_input)

    except Exception as e:
        response = (
            "⚠️ Sorry, something went wrong while processing your request.\\n\\n"
            f"Error details: `{str(e)}`"
        )

    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

# Sidebar info
with st.sidebar:
    st.header("📌 Example Questions")
    st.markdown("- What does EVA do?")
    st.markdown("- What does CAM do?")
    st.markdown("- How does PHIL work?")
    st.markdown("- What are the benefits of Thoughtful AI agents?")
    st.markdown("- Tell me about Thoughtful AI's agents")