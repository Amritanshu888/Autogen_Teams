#!/usr/bin/env python
# coding: utf-8

# # Loading Team State from a File

# In[1]:


import asyncio
from autogen_core import CancellationToken
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
model_client = OpenAIChatCompletionClient(model='gpt-4o', api_key=api_key)


# In[6]:


import json

with open('team_state.json', 'r') as f:
    team_state = json.load(f)

team_state


# In[7]:


from autogen_agentchat.conditions import MaxMessageTermination

agent_1 = AssistantAgent(
    name='Writer_1',
    model_client=model_client,
    system_message="You are a helpful assistant. Give the output in less than 30 words",
)

agent_2 = AssistantAgent(
    name='Writer_2',
    model_client=model_client,
    system_message="You are a helpful assistant.Give the output in less than 30 words",
)

terminationCondition = MaxMessageTermination(max_messages=3)

new_agent_team = RoundRobinGroupChat(participants=[agent_1, agent_2],termination_condition=terminationCondition)


# In[8]:


await new_agent_team.load_state(team_state)


# In[9]:


from autogen_agentchat.ui import Console

stream = new_agent_team.run_stream(task="What was the last line of Poem you wrote?")

await Console(stream)


# In[ ]:




