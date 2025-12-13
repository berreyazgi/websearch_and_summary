import os

from dotenv import load_dotenv
from openai import OpenAI


def run_openai(model :str, prompt :str):

    load_dotenv()
    OpenAI.my_api_key = os.getenv("OPENAI_API_KEY")

    client = OpenAI()
    response = client.responses.create(
        model=model,
        input=prompt
    )
    # print(response) # DEBUG
    return response
