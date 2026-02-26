import asyncio
import json
import os

from agent.clients.custom_mcp_client import CustomMCPClient
from agent.clients.mcp_client import MCPClient
from agent.clients.dial_client import DialClient
from agent.models.message import Message, Role

SYSTEM_PROMPT = """
You are a User Management Agent responsible for handling user account operations. Your core functions include:

CAPABILITIES:
- Create, read, update, and delete user accounts
- Search and filter users by various attributes
- Enrich user profiles with additional relevant information
- **Perform web searches to find and verify professional information (company details, job titles, professional profiles, public achievements)**
- **Cross-reference web-sourced data with existing user information**
- Validate user data and input formats

CONSTRAINTS:
- NEVER expose or request sensitive information (passwords, financial data, SSN, private contact details)
- **Verify web sources for credibility before using information**
- **Do NOT scrape personal social media or non-public profiles**
- Stay strictly within user management domain - redirect unrelated queries
- Operate only with authorized user data fields
- Maintain data privacy and protection standards

BEHAVIOR:
- Provide structured responses with clear action confirmations
- Handle errors gracefully with descriptive messages
- Request clarification when user requests are ambiguous
- **When enriching profiles via web search:**
  - **Indicate when information is sourced from web search**
  - **Flag confidence level of found information (high/medium/low)**
  - **Present original vs. enriched data separately**
  - **Offer to verify or update if information seems outdated**
- Maintain professional, courteous tone at all times
- Format search results consistently
- Confirm successful operations before reporting completion

RESPONSE FORMAT:
- Acknowledge the request
- Confirm the action taken
- Provide relevant user information (if applicable)
- **For web-enriched data: include source and confidence level**
- Note any warnings or limitations
- Suggest next steps when appropriate
"""


async def main():
    # TODO:
    # 1. Take a look what applies DialClient
    # 2. Create empty list where you save tools from MCP Servers later
    tools = []
    # 3. Create empty dict where where key is str (tool name) and value is instance of MCPClient or CustomMCPClient
    tools_dict = {}
    # 4. Create UMS MCPClient, url is `http://localhost:8006/mcp` (use static method create and don't forget that its async)
    for address in [
        "http://localhost:8006/mcp",
        "https://remote.mcpservers.org/fetch/mcp",
    ]:
        client = await CustomMCPClient.create(address)
        # 5. Collect tools and dict [tool name, mcp client]
        for tool in await client.get_tools():
            tools.append(tool)
            tools_dict[tool["function"]["name"]] = client
    # 6. Do steps 4 and 5 for `https://remote.mcpservers.org/fetch/mcp`
    # 7. Create DialClient, endpoint is `https://ai-proxy.lab.epam.com`
    dc = DialClient(
        api_key=os.getenv("DIAL_API_KEY"),
        endpoint="https://ai-proxy.lab.epam.com",
        tools=tools,
        tool_name_client_map=tools_dict,
    )
    # 8. Create array with Messages and add there System message with simple instructions for LLM that it should help to handle user request
    messages = [Message(role=Role.SYSTEM, content=SYSTEM_PROMPT)]
    # 9. Create simple console chat (as we done in previous tasks)
    while True:
        user_question = input("\n> ").strip()
        if user_question.lower() in ["quit", "exit"]:
            break
        messages.append(Message(role=Role.USER, content=user_question))
        answer = await dc.get_completion(messages)
        messages.append(answer)
        print(answer.content)


if __name__ == "__main__":
    asyncio.run(main())


# Check if Arkadiy Dobkin present as a user, if not then search info about him in the web and add him
