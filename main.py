from agents import Agent, Runner, function_tool, RunContextWrapper
from connection import config
from pydantic import BaseModel
import asyncio
from dotenv import load_dotenv


class UserInfo(BaseModel):
    User_id:  int | str
    name: str

user = UserInfo(
    User_id = 12345,
    name = "John Doe"
)   

@function_tool
def get_user_info(wrapper: RunContextWrapper[UserInfo]):
    return f'The user info is {wrapper.context}'



Personal_agent = Agent(
    name ="Personal Agent",
    instructions ="A personal agent to assist with daily tasks and queries.",
    tools = [get_user_info],
)

async def main():
    
    result = await Runner.run(
        Personal_agent,
        "What is the user name?",
        run_config  = config,
        context = user
    )
    print(result.final_output)



if __name__ == "__main__":
    asyncio.run(main())
