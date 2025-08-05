from autogen_agentchat.agents import AssistantAgent, UserProxyAgent, SocietyOfMindAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.tools.mcp import StdioServerParams, mcp_server_tools
from autogen_agentchat.conditions import TextMentionTermination
from dotenv import load_dotenv
from autogen_agentchat.ui import Console
import os
import asyncio
load_dotenv()

api_key = os.getenv('OPENAI_API_KEY')
tavily_api_key = os.getenv('TAVILY_API_KEY')

model_client = OpenAIChatCompletionClient(model='gpt-4o-mini')

async def main():
    tavily_params = StdioServerParams(
        command='npx',
        args=[
        "-y",
        "mcp-remote",
        f"https://mcp.tavily.com/mcp/?tavilyApiKey={tavily_api_key}"
        ],
        read_timeout_seconds=60,
    )
    tavily_mcp_tools =  await mcp_server_tools(server_params=tavily_params)

    arxiv_params = StdioServerParams(
        command='uv',
        args=[
                "tool",
                "run",
                "arxiv-mcp-server",
                "--storage-path", "./arxiv_storage",
        ],
        read_timeout_seconds=60,
    )
    arxiv_mcp_tools =  await mcp_server_tools(server_params=arxiv_params)



    web_search_agent = AssistantAgent(
        name = 'WebSearchAgent',
        description= 'An agent for searching the web for information.',
        model_client=model_client,
        tools=(tavily_mcp_tools + arxiv_mcp_tools),
        reflect_on_tool_use=True,
        system_message='''
            You are a web search agent.
            Your only tool is search_web - use it to find the information you need.

            You make only one search call at a time.
            If you dont have any topic for news ask topic to UserProxyInner
            Once you have the results, you never do summarization on them.
        ''',
    )

    qury_agent = AssistantAgent(
        name = 'QueryAgent',
        description= 'An agent for asking input from user.',
        model_client=model_client,
        reflect_on_tool_use=False,
        system_message='''
            You are a query agent.

            you ask UserProxyInner for the topic
        ''',
    )

    user_proxy_agent = UserProxyAgent(
        name ='UserProxyInner',
        description='you are a user proxy agent',
        input_func=input
    )

    summarizer_agent = AssistantAgent(
        name = 'SummarizerAgent',
        description= 'An agent for summarizing the content.',
        model_client=model_client,
        reflect_on_tool_use=True,
        system_message='''
            You are a summarizer agent.

            you summarize the resuls of WebSearchAgent
        ''',
    )

    inner_outer_termination = TextMentionTermination(text='TERMONATE')

    inner_team = RoundRobinGroupChat([qury_agent, user_proxy_agent, web_search_agent, summarizer_agent], termination_condition=inner_outer_termination, max_turns=4)

    society_of_mind_agent = SocietyOfMindAgent("society_of_mind", team=inner_team, model_client=model_client,response_prompt='Output a standalone response to the original request under 50 words, without mentioning any of the intermediate discussion.')

    translate_agent = AssistantAgent(
            "assistant3", model_client=model_client, system_message="You will get language from UserProxyOuter and translate the content to that Language said by UserProxyOuter.\
                                                                    Dont translate without UserProxyOuter's input."
        )
    qury_agent2 = AssistantAgent(
        name = 'QueryAgent2',
        description= 'An agent for asking input from user.',
        model_client=model_client,
        reflect_on_tool_use=False,
        system_message='''
            You are a query agent.

            you ask UserProxyOuter for the language in which you want to translate the content.
        ''',
    )
    user_proxy_agent_outer = UserProxyAgent(
        name ='UserProxyOuter',
        description='you are a user proxy agent',
        input_func=input
    )

    team = RoundRobinGroupChat([society_of_mind_agent, qury_agent2,user_proxy_agent_outer, translate_agent], termination_condition=inner_outer_termination, max_turns=4)


    stream = team.run_stream(task = 'Give me details about latest news?')

    await Console(stream)

if (__name__ == '__main__'):
    asyncio.run(main())