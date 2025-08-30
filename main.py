from agents import Agent , Runner,trace,function_tool
from connection import config
import requests
import asyncio
from dotenv import load_dotenv



API_URL = "https://hackathon-apis.vercel.app/api/products"



@function_tool
def fetch_products():
    try:
        response = requests.get(API_URL)
        response.raise_for_status()  # agar error aya to throw karega
        data = response.json()
        return data
    except Exception as e:
        print("Error fetching products:", e)
        return None



Shopping_Assistant=Agent(
    name='Shopping assistant',
    instructions="""you are a shopping assistant agent your work is to provide info about products by using function tool.""",
    tools=[fetch_products]
)


async def main():
    result= await Runner.run(
        Shopping_Assistant,
        'show me all products with description and price  ',
        run_config=config
    )
    print('Agents response:')
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
