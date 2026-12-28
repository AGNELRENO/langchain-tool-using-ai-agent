
import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from src.tools import TOOLS


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

if not API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY is missing. Check your .env file."
    )


# ==========================================
# 2. INITIALIZE GEMINI
# ==========================================

llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=API_KEY
)


# ==========================================
# 3. CREATE LANGCHAIN AGENT
# ==========================================

agent = create_agent(
    model=llm,
    tools=TOOLS,
    system_prompt="""
You are an intelligent AI tool-using assistant.

Your responsibilities:

1. Answer simple general questions directly.
2. Use calculator for mathematical calculations.
3. Use web_search for current information.
4. Use multiple tools when a task requires multiple steps.
5. Never invent tool results.
6. If a tool fails, explain the failure.
7. Provide a clear final answer.

Decide independently when tools are necessary.
Do not call tools unnecessarily.
"""
)


# ==========================================
# 4. RUN AGENT AND CAPTURE EXECUTION LOGS
# ==========================================

def run_agent(question):

    trace = []

    try:

        trace.append(f"USER QUESTION: {question}")

        result = agent.invoke({
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        })

        # Capture tool execution logs
        for message in result["messages"]:

            if getattr(message, "tool_calls", None):

                for call in message.tool_calls:

                    trace.append(
                        f"TOOL SELECTED: {call['name']}"
                    )

                    trace.append(
                        f"TOOL INPUT: {call['args']}"
                    )

            if getattr(message, "type", None) == "tool":

                trace.append(
                    f"TOOL RESULT ({message.name}): "
                    f"{message.content}"
                )

        # Extract final answer
        final_content = result["messages"][-1].content

        if isinstance(final_content, str):

            final_answer = final_content

        elif isinstance(final_content, list):

            final_answer = "\n".join(
                block["text"]
                for block in final_content
                if isinstance(block, dict)
                and block.get("type") == "text"
            )

        else:

            final_answer = str(final_content)

        trace.append("AGENT EXECUTION COMPLETED")

        return final_answer, trace

    except Exception as error:

        trace.append(f"AGENT ERROR: {str(error)}")

        return (
            f"Agent execution failed: {error}",
            trace
        )


# ==========================================
# 5. TERMINAL EXECUTION
# ==========================================

if __name__ == "__main__":

    question = input("\nEnter your question: ")

    answer, logs = run_agent(question)

    print("\n========== EXECUTION LOGS ==========")

    for log in logs:
        print(log)

    print("\n========== FINAL ANSWER ==========")

    print(answer)
