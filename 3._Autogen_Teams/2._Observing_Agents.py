#!/usr/bin/env python
# coding: utf-8

# # Observe a running team in Autogen

# In[1]:


import asyncio
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
model_client = OpenAIChatCompletionClient(model='gpt-4o', api_key=api_key)


# In[ ]:


from autogen_agentchat.agents import AssistantAgent
plot_agent = AssistantAgent(
    name = 'plot_writer',
    model_client=model_client,
    system_message="You create engaging plots for stories. Focus on the Knight's journey.compelte it in 10 words"
)

character_agent = AssistantAgent(
    name = 'character_writer',
    model_client=model_client,
    system_message="You develop characters. Describe the knight and the dragon in detail, including their motivations and backgrounds.compelte it in 10 words"
)

ending_agent = AssistantAgent(
    name = 'ending_writer',
    model_client=model_client,
    system_message="You wrute engaging endings. conclude the story with a twist. compelte it in 10 words"
)


# In[ ]:


from autogen_agentchat.teams import RoundRobinGroupChat

team = RoundRobinGroupChat(
    [plot_agent, character_agent, ending_agent],
    max_turns=3
)


# In[9]:


from autogen_agentchat.base import TaskResult

async for message in team.run_stream(task = 'Write a poem on the Spring Season'):
    if isinstance(message,TaskResult):
        print(f"Stop Reason: {message.stop_reason}")
    else:
        print((message))


# In[10]:


from autogen_agentchat.ui import Console

await Console(team.run_stream(task = 'Write a poem on the Spring Season'))


# In[ ]:




