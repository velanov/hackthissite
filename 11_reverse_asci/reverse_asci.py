import re
import requests

cookies = {"HackThisSite": "xxxxx"} #insert cookie here

# GET the page
response = requests.get("https://www.hackthissite.org/missions/prog/11/", cookies=cookies)
html = response.text

match = re.search(r'Generated String: (.+?)<br', html)
generated_string = match.group(1)

match = re.search(r'Shift: (-?\d+)', html)
shift = int(match.group(1))

for char in generated_string:
    if not char.isdigit():
        separator = char
        break

parts = generated_string.split(separator)


for char in generated_string:

    parts = [x for x in parts if x != '']

    result = ""
    for num in parts:
        result += chr(int(num) - shift)

print(result)

data = {"solution": result, "submitbutton": "submit"}

headers = {"Referer": "https://www.hackthissite.org/missions/prog/11/index.php"}

post_response = requests.post(
    "https://www.hackthissite.org/missions/prog/11/index.php",
    cookies=cookies,
    data=data,
    headers=headers
)