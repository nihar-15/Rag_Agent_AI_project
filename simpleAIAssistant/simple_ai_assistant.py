
import os
import json

from openai import OpenAI
from dotenv import load_dotenv

from tools import TOOLS, execute_tool


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

MODEL = "qwen2.5:0.5b"


# --------------------------------------------------
# CONVERSATION HISTORY
# --------------------------------------------------

conversation_history = [
    {
        "role": "system",
        "content": """
        You are Niku AI, a helpful and intelligent AI assistant.

        You can answer general questions and have access to
        external tools when required.

        Available tools:

        1. get_weather(city)
           Use this when the user asks about weather,
           temperature, humidity, rain or weather conditions.

        2. get_current_time(city)
           Use this when the user asks about current local
           time, date or day in a city.

        Rules:

        - Use tools when real-time external information is needed.
        - Never invent weather or current time information.
        - Extract the city name from the user's question.
        - If a city is missing, ask the user for clarification.
        - You can call multiple tools when necessary.
        - After receiving tool results, explain them naturally.
        - For general knowledge questions, answer directly.
        - Maintain conversation context.
        """
    }
]


# --------------------------------------------------
# PROCESS USER QUERY
# --------------------------------------------------

def process_user_query(user_input: str) -> str:

    history_length = len(conversation_history)

    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    try:

        # Allow multiple tool-calling rounds.
        # This also allows the LLM to process tool results
        # and request another tool if needed.

        for iteration in range(5):

            print("\nThinking...")

            response = client.chat.completions.create(
                model=MODEL,
                messages=conversation_history,
                tools=TOOLS,
                tool_choice="auto",
                temperature=0.3
            )

            assistant_message = response.choices[0].message

            # ------------------------------------------
            # CASE 1: LLM REQUESTED TOOL EXECUTION
            # ------------------------------------------

            if assistant_message.tool_calls:

                print("\nTool execution requested!")

                # Preserve the assistant's tool-call message
                # in the conversation history.

                conversation_history.append(
                    assistant_message.model_dump(exclude_none=True)
                )

                for tool_call in assistant_message.tool_calls:

                    tool_name = tool_call.function.name

                    tool_arguments = json.loads(
                        tool_call.function.arguments
                    )

                    print(f"\nExecuting tool: {tool_name}")
                    print(f"Arguments: {tool_arguments}")

                    # Execute the actual Python function.

                    tool_result = execute_tool(
                        tool_name,
                        tool_arguments
                    )

                    print(f"Tool result: {tool_result}")

                    # Send the result back to the LLM.

                    conversation_history.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": json.dumps(tool_result)
                    })

                # Continue the loop.
                # The LLM now receives the tool results and
                # can generate a user-facing answer.

                continue

            # ------------------------------------------
            # CASE 2: NORMAL LLM RESPONSE
            # ------------------------------------------

            final_answer = assistant_message.content or (
                "I couldn't generate a response."
            )

            conversation_history.append({
                "role": "assistant",
                "content": final_answer
            })

            return final_answer

        return "I couldn't complete the request within the tool-call limit."

    except Exception as error:

        print(f"\nError: {error}")

        # Remove incomplete messages from this interaction
        # so that conversation history remains consistent.

        del conversation_history[history_length:]

        return "Sorry, something went wrong while processing your request."


# --------------------------------------------------
# MAIN INTERACTIVE LOOP
# --------------------------------------------------

def main():

    print("\n===================================")
    print("       Welcome to Niku AI")
    print("===================================")

    print("\nAsk me anything!")
    print("Type 'exit' to quit.\n")

    while True:

        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("\nNiku AI: Goodbye!")
            break

        if not user_input:
            continue

        response = process_user_query(user_input)

        print(f"\nNiku AI: {response}\n")


if __name__ == "__main__":
    main()
