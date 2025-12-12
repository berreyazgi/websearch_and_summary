from dotenv import load_dotenv
from openai import OpenAI
from ironpdf import *

from helper import get_content_seperator


def run_openai(model :str, prompt :str):

    load_dotenv()

    client = OpenAI()
    response = client.responses.create(
        model=model,
        input=prompt
    )
    return response

def merge_content(content_list: str, content_seperator: str):

    merged_content = content_seperator.join(content_list)
    return merged_content

def generate_pdf(content: str, _keyword: str):

    merged_keyword = _keyword.replace(" ", "_")
    renderer = ChromePdfRenderer()
    pdf = renderer.RenderHtmlAsPdf(content)
    pdf.SaveAs("results-" + merged_keyword + ".pdf")
