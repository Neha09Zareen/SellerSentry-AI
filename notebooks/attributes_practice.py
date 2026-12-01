from bs4 import BeautifulSoup

html = """
<a href="https://amazon.com">
Amazon
</a>
"""

soup = BeautifulSoup(html, "html.parser")

link = soup.find("a")

print(link)
print(link.text)
print(link["href"])