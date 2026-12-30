from uuid import uuid4

from dotenv import load_dotenv
from groq import BadRequestError
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call, ModelResponse
from langchain.agents.structured_output import ToolStrategy
from langchain.messages import HumanMessage, AIMessage
from langgraph.checkpoint.memory import InMemorySaver

from models import model
from tools import calculate_right_refund, get_today_date
from tools import issue_refund_ticket, get_user_purchase_history
from prompts import agent_system_prompt
from objects import Answer

load_dotenv()


@wrap_model_call
def plain_text_to_answer(request, handler):
    """If Groq rejects a plain-text reply, use that text as the Answer."""
    try:
        return handler(request)
    except BadRequestError as e:
        error = e.body.get("error", {}) if isinstance(e.body, dict) else {}
        text = error.get("failed_generation")
        if error.get("code") != "tool_use_failed" or not text:
            raise
        return ModelResponse(
            result=[AIMessage(content=text)],
            structured_response=Answer(answer=text, conversation=True),
        )


agent = create_agent(
    model=model,
    system_prompt=agent_system_prompt,
    tools=[calculate_right_refund, get_user_purchase_history, issue_refund_ticket, get_today_date],
    response_format=ToolStrategy(Answer),
    middleware=[plain_text_to_answer],
    checkpointer=InMemorySaver(),
)


def run_conversation():
    config = {"configurable": {"thread_id": str(uuid4())}}

    text = "I would like to request a refund"
    print(text)

    question = HumanMessage(content=text)
    conversation = True

    while conversation:
        response = agent.invoke({"messages": question}, config=config)
        structured_response = response["structured_response"]

        print(structured_response.answer)

        conversation = structured_response.conversation

        if conversation:
            user_input = input("reply: \n")
            question = HumanMessage(content=user_input)

    print("the job is done!")


run_conversation()