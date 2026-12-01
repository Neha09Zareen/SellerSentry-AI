import requests
from bs4 import BeautifulSoup


def scrape_seller(url):

    headers = {
        "User-Agent":
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    # -------------------------
    # Seller Information
    # -------------------------

    seller_name = soup.find(id="seller-name")

    feedback = soup.find(
        class_="feedback-detail-description"
    )

    average_rating = feedback.find(
        class_="a-icon-alt"
    )

    positive_feedback = feedback.find("b")

    feedback_text = feedback.get_text()

    start = feedback_text.find("(")
    end = feedback_text.find(")")

    ratings_count = feedback_text[start + 1:end]

    # -------------------------
    # Star Distribution
    # -------------------------

    five_star = soup.find(id="percentFiveStar").get_text(strip=True)

    four_star = soup.find(id="percentFourStar").get_text(strip=True)

    three_star = soup.find(id="percentThreeStar").get_text(strip=True)

    two_star = soup.find(id="percentTwoStar").get_text(strip=True)

    one_star = soup.find(id="percentOneStar").get_text(strip=True)

    # -------------------------
    # Return Seller Data
    # -------------------------

    seller_data = {

        "seller_name":
        seller_name.get_text(strip=True),

        "average_rating":
        average_rating.get_text(strip=True),

        "positive_feedback":
        positive_feedback.get_text(strip=True),

        "ratings_count":
        ratings_count,

        "five_star":
        five_star,

        "four_star":
        four_star,

        "three_star":
        three_star,

        "two_star":
        two_star,

        "one_star":
        one_star

    }

    return seller_data