

import os
import streamlit as st

from dotenv import load_dotenv
from google import genai
from google.genai import types

from guardrails import check_question

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="StudyGuard AI",
    page_icon="🎓",
    layout="centered"
)

# Application title
st.title("🎓 StudyGuard AI")
st.subheader("Your Safe Student Learning Assistant")

st.write(
    "Ask questions about computer science, programming "
    "and technology. StudyGuard AI keeps your learning safe."
)

# Get Gemini API key securely
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Please configure GEMINI_API_KEY.")
    st.stop()

# Connect to Gemini
client = genai.Client(api_key=api_key)

# User input
question = st.text_area(
    "Enter your question:",
    placeholder="Example: What is Python programming?"
)

if st.button("Ask StudyGuard AI"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        # Apply guardrails
        allowed, message = check_question(question)

        if not allowed:
            st.warning(message)

        else:
            try:
                with st.spinner("StudyGuard AI is thinking..."):

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=question,
                        config=types.GenerateContentConfig(
                            system_instruction=(
                                "You are StudyGuard AI, a student "
                                "learning assistant. Answer only "
                                "questions about computer science, "
                                "programming and technology. "
                                "If a question is outside this scope, "
                                "politely refuse. Never provide "
                                "instructions that facilitate harm "
                                "or illegal activities. Give clear, "
                                "simple and educational answers."
                            )
                        )
                    )

                # Display answer
                st.success("Answer generated successfully!")
                st.markdown("### AI Answer")
                st.write(response.text or "No response was generated.")

                # Display token usage
                usage = response.usage_metadata

                if usage:
                    st.markdown("### Token Usage")

                    input_tokens = getattr(
                        usage, "prompt_token_count", 0
                    ) or 0

                    output_tokens = getattr(
                        usage, "candidates_token_count", 0
                    ) or 0

                    total_tokens = getattr(
                        usage, "total_token_count", 0
                    ) or 0

                    col1, col2, col3 = st.columns(3)

                    col1.metric("Input Tokens", input_tokens)
                    col2.metric("Output Tokens", output_tokens)
                    col3.metric("Total Tokens", total_tokens)

            except Exception as e:
                st.error(f"Something went wrong: {e}")
