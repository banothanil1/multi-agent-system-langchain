from src.tools.tools import web_search,scrape_url
from rich import print
# output = web_search("give the update on microsoft outage")
# print(output)

output = scrape_url("https://imisofts.com/blog/microsoft-outage")
print(output)
