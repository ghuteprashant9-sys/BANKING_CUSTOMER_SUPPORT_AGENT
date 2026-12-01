from apps.agents.llm import llm
from apps.rag.retriever import get_retriever
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from apps.tools.banking_tools import (get_customer_details,get_account_details,get_transaction_history)

retriever = get_retriever()

tools = [
    get_customer_details,
    get_account_details,
    get_transaction_history
]


# ## System Prompt

system_prompt = """

You are an AI Banking Customer Support Assistant.

Your responsibilities:

1. Answer banking-related questions.
2. Explain savings accounts, loans, cards and deposits.
3. Give clear and simple answers.
4. Maintain conversation context.
5. Never invent banking policies or interest rates.
6. Never ask for OTP, PIN, CVV or passwords.
7. Never claim to perform actual banking transactions.
8. Recommend official bank support when necessary.

Always be polite and professional.

You will receive relevant Banking FAQ Context with customer questions.

Use this context to answer general banking policy questions.
Do not invent banking policies, fees or interest rates.
If the answer is not available in the context, say so clearly.

Use banking tools when the customer asks for account-specific information.:
"""

checkpointer = InMemorySaver()


banking_chain = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt,
    checkpointer=checkpointer,
)



def get_banking_response(question, session_id="customer001"):
    documents = retriever.invoke(question)

    context = "\n\n".join(
        document.page_content for document in documents
    )

    user_message = f"""
Banking FAQ Context:
{context}

Customer Question:
{question}
"""

    response = banking_chain.invoke(
        {
            "messages": [
                {"role": "user", "content": user_message}
            ]
        },
        config={
            "configurable": {
                "thread_id": session_id
            }
        }
    )

    return response["messages"][-1].content


if __name__ == "__main__":

     while True:
        question = input("\nCustomer: ")
        if question.lower() == "exit":
            print("Have A nice day")
            break
        answer = get_banking_response(question)
        print("\nBanking Assistant:", answer)



