
from bs4 import BeautifulSoup


def get_type_list():
    return type_list

def get_prompt_list():
    return prompt_list

def get_content_seperator():
    return content_seperator

def get_content(raw_data: str, type_list: list):
    extracted_data = []
    soup = BeautifulSoup(raw_data, 'html.parser')

    for type in type_list:
        extracted_data.append(soup.find_all(type))

    return extracted_data


def build_prompt(_prompt_list: list, _type_list: list):
    for type in _type_list:
        prompt_list.append("<" + type + ">")

    prompt = " ".join(prompt_list)
    return prompt

content_seperator = "--- CONTENT SEPERATOR ---"

type_list = [
    "div",
    "a",
    "span",
    "p",
    "b,"
    "strong",
    "i",
    "em"
]

prompt_list = [
    "IMPORTANT INSTRUCTIONS: You will receive the contents of multiple websites in a single prompt.",
    "Contents of each website are seperated with '" + content_seperator,
    "Using EVERY received website content, generate a single HTML file within your response, containing a structured SUMMARY of all the websites.",
    "IMPORTANT: DO NOT WRITE ANY EXTRA TEXT IN YOUR RESPONSE, ONLY THE HTML CONTENT."
    "Finally, for context, received websites will contain the following HTML elements:"
]

