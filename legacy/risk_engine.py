# ==========================
# SellerSentry AI
# Risk Engine
# ==========================

# ---------- Cleaning Functions ----------

def clean_percentage(text):
    return int(text.replace("%", "").replace("positive", "").strip())


def clean_rating(text):
    return float(text.split()[0])


def clean_review_count(text):
    return int(text.split()[0])


# ---------- Scoring Functions ----------

def score_positive_feedback(value):
    return round((value / 100) * 40, 2)


def score_average_rating(value):
    return round((value / 5) * 25, 2)


def score_ratings_count(value):
    """
    Maximum 15 points.
    Ratings are capped at 1000.
    """

    value = min(value, 1000)

    return round((value / 1000) * 15, 2)


def score_one_star(value):
    """
    Lower one-star percentage is better.
    """

    return round(((100 - value) / 100) * 20, 2)


# ---------- Risk Level ----------

def get_risk_level(score):

    if score >= 90:
        return "Low"

    elif score >= 75:
        return "Medium"

    else:
        return "High"


# ---------- Explanation Generator ----------

def generate_reasons(data):

    reasons = []

    if data["positive_feedback"] < 85:
        reasons.append(
            "Positive feedback is below the recommended 85%."
        )
    else:
        reasons.append(
            "Strong positive customer feedback."
        )

    if data["average_rating"] >= 4.5:
        reasons.append(
            "Excellent average rating."
        )

    elif data["average_rating"] >= 4:
        reasons.append(
            "Good average rating."
        )

    else:
        reasons.append(
            "Average rating needs improvement."
        )

    if data["ratings_count"] < 100:
        reasons.append(
            "Seller has relatively few ratings."
        )

    if data["one_star"] >= 15:
        reasons.append(
            "High percentage of one-star reviews."
        )

    elif data["one_star"] >= 10:
        reasons.append(
            "Moderate percentage of one-star reviews."
        )

    else:
        reasons.append(
            "Low percentage of one-star reviews."
        )

    return reasons


# ---------- Main Function ----------

def calculate_trust_score(seller_data, show_output=False):

    cleaned_data = {

        "seller_name": seller_data["seller_name"],

        "average_rating": clean_rating(
            seller_data["average_rating"]
        ),

        "positive_feedback": clean_percentage(
            seller_data["positive_feedback"]
        ),

        "ratings_count": clean_review_count(
            seller_data["ratings_count"]
        ),

        "five_star": clean_percentage(
            seller_data["five_star"]
        ),

        "four_star": clean_percentage(
            seller_data["four_star"]
        ),

        "three_star": clean_percentage(
            seller_data["three_star"]
        ),

        "two_star": clean_percentage(
            seller_data["two_star"]
        ),

        "one_star": clean_percentage(
            seller_data["one_star"]
        )

    }

    positive_feedback_score = score_positive_feedback(
        cleaned_data["positive_feedback"]
    )

    average_rating_score = score_average_rating(
        cleaned_data["average_rating"]
    )

    ratings_count_score = score_ratings_count(
        cleaned_data["ratings_count"]
    )

    one_star_score = score_one_star(
        cleaned_data["one_star"]
    )

    trust_score = round(

        positive_feedback_score

        + average_rating_score

        + ratings_count_score

        + one_star_score,

        2

    )

    risk_level = get_risk_level(
        trust_score
    )

    reasons = generate_reasons(
        cleaned_data
    )
    
    if show_output:

        print("\n" + "=" * 60)
        print("           SELLERSENTRY AI ANALYSIS")
        print("=" * 60)

        print(f"\nSeller Name        : {cleaned_data['seller_name']}")
        print(f"Average Rating     : {cleaned_data['average_rating']} / 5")
        print(f"Positive Feedback  : {cleaned_data['positive_feedback']}%")
        print(f"Ratings Count      : {cleaned_data['ratings_count']}")

        print("\nStar Distribution")
        print("-" * 60)

        print(f"5★ : {cleaned_data['five_star']}%")
        print(f"4★ : {cleaned_data['four_star']}%")
        print(f"3★ : {cleaned_data['three_star']}%")
        print(f"2★ : {cleaned_data['two_star']}%")
        print(f"1★ : {cleaned_data['one_star']}%")

        print("\nScore Breakdown")
        print("-" * 60)

        print(f"Positive Feedback : {positive_feedback_score}/40")
        print(f"Average Rating    : {average_rating_score}/25")
        print(f"Ratings Count     : {ratings_count_score}/15")
        print(f"One-Star Reviews  : {one_star_score}/20")

        print("\nFinal Result")
        print("-" * 60)

        print(f"Trust Score : {trust_score}/100")
        print(f"Risk Level  : {risk_level}")

        print("\nReasons")

        for reason in reasons:
            print(f"• {reason}")

        print("=" * 60)

    return {

        **cleaned_data,

        "positive_feedback_score": positive_feedback_score,
        "average_rating_score": average_rating_score,
        "ratings_count_score": ratings_count_score,
        "one_star_score": one_star_score,

        "trust_score": trust_score,
        "risk_level": risk_level,
        "reasons": reasons

    }