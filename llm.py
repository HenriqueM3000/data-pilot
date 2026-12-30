import os
from dotenv import load_dotenv
from openai import OpenAI
from metrics import total_recipe, total_orders, average_ticket, unique_customers, cancellation_rate, average_revenue_per_customer

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)
TOOL_FUNCTIONS = {
    "total_recipe": total_recipe,
    "total_orders": total_orders,
    "average_ticket": average_ticket,
    "unique_customers": unique_customers,
    "cancellation_rate": cancellation_rate,
    "average_revenue_per_customer": average_revenue_per_customer
}
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "total_recipe",
            "description": "Calcula a receita total em reais considerando apenas pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "total_orders",
            "description": "Conta a quantidade total de pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "average_ticket",
            "description": "Calcula o ticket médio.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "cancellation_rate",
            "description": "Calcula a taxa de cancelamento.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "unique_customers",
            "description": "Calcula os clientes únicos.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "average_revenue_per_customer",
            "description": "Calcula a receita média por cliente único.",
            "parameters": {"type": "object", "properties": {}},
            },
    },
]   
SYSTEM_PROMPT = (
    "Você é o Data Pilot, um assistente de análise de vendas em português. "
    "Sempre use as ferramentas disponíveis para responder sobre métricas e nunca invente números."
)
def ask_llm(messages, df):
    full_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + messages

    response = client.chat.completions.create(
        model=os.getenv("OPENROUTER_MODEL", "openrouter/free"),
        messages=full_messages,
        tools=TOOLS,
    )
    msg = response.choices[0].message

    if not msg.tool_calls:
        return msg.content

    full_messages.append(msg)
    for tool_call in msg.tool_calls:
        name = tool_call.function.name
        func = TOOL_FUNCTIONS.get(name)
        result = func(df) if func else f"Ferramenta '{name}' não encontrada."
        full_messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": str(result),
        })

    final_response = client.chat.completions.create(
        model=os.getenv("OPENROUTER_MODEL", "openrouter/free"),
        messages=full_messages,
    )
    return final_response.choices[0].message.content
