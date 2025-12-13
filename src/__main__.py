import requests as req
from seleniumbase import Driver

from helper import get_content, get_type_list, get_content_seperator, build_prompt, get_prompt_list
from search import search_google, get_url
from summarize import merge_content, generate_pdf
from src.ai import run_openai

url_list = []
content_list = []

def main():
    print("\n -----------------------\n  WEB SEARCH SUMMARIZER \n -----------------------\n ")
    query = input("Enter search keywords\n")
    driver = Driver(uc=True, headless=False)
    search_google(driver, query)

    for i in range(5):
        url = get_url(driver, i)
        url_list.append(url)

    for url in url_list:
        response = req.get(url)
        response.encoding = "utf-8"
        if (response.status_code == 200):
            content = response.text
            extracted = get_content(content, get_type_list())
            content_list.append(extracted)
            print("Fetch successful for URL " + url)
        else:
            print("Fetch failed for URL " + url + "\nResponse code: " + str(response.status_code))


    merged_content = merge_content(content_list, get_content_seperator())
    prompt = build_prompt(get_prompt_list(), get_type_list(), merged_content)
    print("PROMPT LENGTH:" + str(len(prompt)))
    ai_response = run_openai("gpt-5-mini", prompt)
    response_text = ai_response.output_text

    with open("ai_response.txt", "w", encoding="utf-8") as f:
        f.write(str(response_text))
    generate_pdf(response_text, query)

if __name__ == '__main__':
    main()