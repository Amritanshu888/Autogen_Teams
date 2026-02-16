#!/usr/bin/env python
# coding: utf-8

# # Managing Team State - Saving and Loading Teams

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


# In[2]:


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

agent_team = RoundRobinGroupChat(participants=[agent_1, agent_2],termination_condition=terminationCondition)


# In[3]:


from autogen_agentchat.ui import Console

stream = agent_team.run_stream(task="Write a poem about the sea in 3 lines")

await Console(stream)


# In[4]:


team_state = await agent_team.save_state()
print("Team state saved.")
print(team_state)


# In[5]:


await agent_team.reset()


# In[6]:


stream = agent_team.run_stream(task="What was the last line of Poem you wrote?")

await Console(stream)


# In[7]:


await agent_team.load_state(team_state)


# In[8]:


stream = agent_team.run_stream(task="What was the last line of Poem you wrote?")

await Console(stream)


# In[9]:


team_state


# In[10]:


type(team_state)


# # if its a dict, it can be serialized to a file or written to a database

# In[11]:


import json


# In[12]:


with open('team_state.json', 'w') as f:
    json.dump(team_state, f)


# In[ ]:




