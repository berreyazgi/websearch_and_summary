# <span style="color:#1B3C53; font-weight:800">AI-ASSISTED WEB SEARCH SUMMARIZER</span>

---
## <span style="color:#1B3C53; font-weight:800">Tech Stack</span>
- <strong>Selenium</strong>, for browser automation.
- <strong>SeleniumBase</strong>, for achieving undetectable web drivers.
- <strong>BeautifulSoup4</strong>, for parsing HTML.
- <strong>OpenAI API</strong>, for inspecting and summarizing website contents.
- <strong>Weasyprint</strong>, for converting response HTML into a PDF document.
## <span style="color:#1B3C53; font-weight:800">Setup</span>

### <span style="color:#1B3C53; font-weight:800">I. Install Requirements</span>
Go into project's root directory and <strong>/src</strong> folder. <br>Open a terminal/CMD and enter:<br><br> `pip install -r requirements`
<br>
<br>

### <span style="color:#1B3C53; font-weight:800">II. Assign Environment Variables</span>
In <strong>src</strong> folder, create a file named `.env` <br><br>Then, enter your OpenAI key in format below: <br>

`OPENAI_API_KEY=XXXXXXXXXXXXXXXXXXXX`

> Replace 'XXXXXXXXXXXXXXXXXXXX' with your actual OpenAI API key.

<br>

<br>

---
<br>

## <span style="color:#1B3C53; font-weight:800">Run the app</span>


I.  Run `__main__.py`. <br><br>
II. Enter a key phrase or keyword, press <strong>ENTER.</strong>

>### <span style=" font-weight:800">Outputs</span>
>
>The resulting PDF file will be exported into <strong>src</strong> folder, with the naming format:<br>
`result-your_keywords.pdf`<br>
><br>
>Additionally, response text from the AI model will be saved to `ai_response.txt` file under <strong>src</strong> folder.



