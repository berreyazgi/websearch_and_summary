import re
from bs4 import BeautifulSoup


def get_type_list():
    return type_list

def get_prompt_list():
    return prompt_list

def get_content_seperator():
    return content_seperator

def get_content(raw_data: str, type_list: list):
    extracted_data = []
    unfiltered_content = [] # double array
    soup = BeautifulSoup(raw_data, 'html.parser')

    for type in type_list:
        unfiltered_content.append(soup.find_all(type)) # gets arrays

    for sub_array in unfiltered_content:
        for i in sub_array:
            _text = i.get_text()
            extracted_data.append(_text)

    return extracted_data


def build_prompt(_prompt_list: list, _type_list: list, _merged_content: str):
    for type in _type_list:
        prompt_list.append("<" + type + ">")

    prompt = " ".join(str(x) for x in prompt_list)

    cleaned_content = re.sub(r'\s+', ' ', _merged_content).strip()
    cleaned_content = cleaned_content.replace('\\n', '')
    cleaned_content = cleaned_content.replace("\r", '')
    cleaned_content = cleaned_content.replace("'", '')
    cleaned_content = cleaned_content.replace(",", '')
    cleaned_content = cleaned_content.replace("  ", ' ')

    prompt += " WEBSITE CONTENTS: " + cleaned_content
    # print(str(cleaned_content)) # DEBUG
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

