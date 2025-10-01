import requests
from pprint import pprint

url = "https://api.intelligence.io.solutions/api/v1/chat/completions"

headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer io-v2-eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJvd25lciI6IjBiY2E4MTcwLWQwOWQtNDAwZi04NzZlLTg5MWJkYTE3MWFlNCIsImV4cCI6NDkwODY2OTIzN30.YQVCODWEw-EzoPZemRBtBy_2nuVMdt2rIHCz3_fLqNhipOuwKNynFY6DJp8iMqiwLX6nw2tHl5tT1uk-evF_qQ"
}

data = {
    "model": "deepseek-ai/DeepSeek-R1-0528",
    "messages": [
        {
            "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "Hello!"
        }
    ]
}

response = requests.post(url, headers=headers, json=data)

data = response.json()
pprint(data)

text = data['choices'][0]['message']['content']


# Пытаемся сначала по строгому разделителю, иначе — по '</think>',
# а если тега вообще нет, выводим весь текст.
try:
    print(text.split('</think>\n\n', 1)[1])
except IndexError:
    print(text.split('</think>', 1)[-1].lstrip())

