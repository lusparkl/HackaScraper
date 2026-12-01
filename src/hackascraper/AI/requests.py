from prompts import GET_DATA_PROMPT
from hackascraper.models import HackathonInfo
from openai import OpenAI
from dotenv import load_dotenv
from os import getenv

load_dotenv()
client = OpenAI(
    api_key=getenv("OPENAI_API_KEY")
)

def get_hackathon_info(*, description: str):
    response = client.responses.parse(
        model = "gpt-6-luna",
        instructions = GET_DATA_PROMPT,
        input = description,
        text_format=HackathonInfo
        )

    return response.output_parsed
    
