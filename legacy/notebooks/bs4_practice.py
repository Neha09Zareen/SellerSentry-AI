from bs4 import BeautifulSoup

html = """
<h1>SellerSentry AI</h1>

<p class="trust">Trust Score: 82</p>

<p class="risk">Risk Level: Low</p>

<p class="reviews">Positive Reviews: 150</p>
"""

soup = BeautifulSoup(html, "html.parser")
print(soup)

heading = soup.find("h1")
print(heading.text)

paragraph = soup.find("p")
print(paragraph.text)

paragraphs = soup.find_all("p")
print(paragraphs)

for paragraph in paragraphs:
    print(paragraph.text)

trust_score = soup.find(class_="trust")
print(trust_score)
