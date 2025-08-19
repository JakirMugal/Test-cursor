import asyncio
from mcp_use import MCPAgent, MCPClient
from langchain_groq import ChatGroq


# ⚠️ Put your Groq API key here directly
GROQ_API_KEY =""


async def run_agent(url: str, user_prompt: str):
    """
    Run an MCPAgent with Playwright MCP + Groq LLM on a given URL & user instruction
    """

    # 1. Configure Playwright MCP (headless)
    client = MCPClient(config={
        "mcpServers": {
            "playwright-mcp": {
                "command": "npx",
                "args": ["@playwright/mcp@latest","--headless","--ignore-https-errors"]
            }
        }
    })

    # 2. Initialize Groq LLM (direct API key usage)
    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model_name = "meta-llama/llama-4-scout-17b-16e-instruct",
        temperature=0.2
    )

    # 3. Create MCP Agent
    agent = MCPAgent(llm=llm, client=client, max_steps=20)

    # 4. Build combined task
    query = f"Open {url} and then {user_prompt}"

    # 5. Run the agent
    result = await agent.run(query)

    # 6. Close sessions
    await client.close_all_sessions()

    return result


if __name__ == "__main__":
    url = "https://www.gucci.com/us/en/pr/men/shoes-for-men/sneakers-for-men/mens-gucci-re-web-sneaker-p-831661AAEX31341"
    user_prompt = '''
    I am giving you a product page of a sneaker. 
    Please extract the product details like name, price, image, description, product details, Material etc. 
    '''

    final_result = asyncio.run(run_agent(url, user_prompt))
    print("\n=== Agent Result ===\n")
    print(final_result)
