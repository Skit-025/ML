# Let's scrape a website  using bs4 and implement multithreading

from bs4 import BeautifulSoup as Bs
import requests
import threading

urls=[
    'https://docs.langchain.com/oss/python/langchain/overview',
    'https://docs.langchain.com/oss/python/langchain/middleware/built-in',
    'https://docs.langchain.com/oss/python/langchain/human-in-the-loop'
]
def scraper(url):
    response=requests.get(url)
    data=Bs(response.content,'html.parser')
    print(f'Fetched {len(data.text)} number of characters from {url}')

threads=[]

for url in urls:
    thread=threading.Thread(target=scraper,args=(url,))
    threads.append(thread)
    thread.start()

# Join to main thread
for thread in threads:
    thread.join()

print('Scraping Done!!')

# Better approach 
from concurrent.futures import ThreadPoolExecutor as tp
import requests as req
from bs4 import BeautifulSoup as bs
urls=[
        'https://docs.langchain.com/oss/python/langchain/overview',
    'https://docs.langchain.com/oss/python/langchain/middleware/built-in',
    'https://docs.langchain.com/oss/python/langchain/human-in-the-loop'
]

def web_scraper(url):
    print(f'Scraping on url{url}')
    response=req.get(url)
    data=bs(response.content,'html.parser')
    print(f'Data fetched: {data.text}')
    return data.text

# Use ThreadPoolExecutor
with tp(max_workers=3)as executor:
    result=executor.map(web_scraper,urls)

# Put those results into a file

with open('file.txt', 'a+', encoding='utf-8') as f:
    for content in result:   # iterate over each result
        f.write(content)
        f.write("\n" + "-"*80 + "\n")  # separator between pages