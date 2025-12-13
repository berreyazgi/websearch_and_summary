from weasyprint import HTML
from bs4 import BeautifulSoup

def merge_content(content_list: list, content_seperator: str):

    merged_content = content_seperator.join(str(x) for x in content_list)
    return str(merged_content)

def generate_pdf(content: str, _keyword: str):

    html = HTML(string=content)
    merged_keyword = _keyword.replace(" ", "_")
    html.write_pdf("results-" + merged_keyword + ".pdf")
