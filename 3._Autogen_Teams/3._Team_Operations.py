#!/usr/bin/env python
# coding: utf-8

# # Team Operations : Reset, Stop, Resume and Abort

# In[1]:


import asyncio
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
model_client = OpenAIChatCompletionClient(model='gpt-4o', api_key=api_key)


# In[2]:


from autogen_agentchat.agents import AssistantAgent
add_1_agent_first = AssistantAgent(
    name = 'add_1_agent_first',
    model_client=model_client,
    system_message="Add 1 to the number, first number is 0. Give result as output"
)

add_1_agent_second = AssistantAgent(
    name = 'add_1_agent_second',
    model_client=model_client,
    system_message="Add 1 to the number. Give result as output."
)
 
add_1_agent_third = AssistantAgent(
    name = 'add_1_agent_third',
    model_client=model_client,
    system_message="Add 1 to the number. Give result as output."
)


# In[3]:


from autogen_agentchat.teams import RoundRobinGroupChat

team = RoundRobinGroupChat(
    [add_1_agent_first, add_1_agent_second, add_1_agent_third],
    max_turns=3
)


# In[4]:


from autogen_agentchat.ui import Console

await Console(team.run_stream())


# # Resuming a Team
# Teams are stateful and maintains the conversation history and context after each run, unless you reset the team.
# 
# 
# We can resume a team to continue from where it left off by calling the run() or run_stream() method without a **new task**
# 

# In[36]:


await Console(team.run_stream())


# In[37]:


await Console(team.run_stream())


# # team resumed from where it left off in the output above, and the first message is from the next agent after the last agent that spoke before the team stopped.

# In[38]:


await Console(team.run_stream(task = 'What was the largest number you got in the result?'))


# # Reset our Team

# In[39]:


await team.reset() # on_reset() on all agents


# In[40]:


await Console(team.run_stream())


# In[ ]:





# In[ ]:





# ## Covered in Future Videos in the Module

# # Aborting a Team

# Different from stopping a team, aborting a team will immediately stop the team and raise a CancelledError exception.

# In[ ]:


from autogen_core import CancellationToken

cancellation_token = CancellationToken()

run2 = asyncio.create_task(
    Console(team.run_stream(task = 'Give a short Story about a lion atmost 40 words',cancellation_token=cancellation_token))
)

await asyncio.sleep(2)
cancellation_token.cancel()

try:
    result = await run2
except asyncio.CancelledError():
    print("Task Was Cancelled")


# In[ ]:




