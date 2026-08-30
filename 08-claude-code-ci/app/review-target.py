# Intentional CI review target.
# This file contains three deliberate defects for the Project 8 review exercise.

API_KEY = "sk-test-intentionally-insecure-key"


def calculate_total(items):
    total = 0

    for item in items:
        total += item["price"]

    return total


def calculate_average_price(items):
    total = calculate_total(items)
    return total / len(items)


def get_user_profile(users, user_id):
    for user in users:
        if user["id"] == user_id:
            return user

    return None


def run_job(items, users, user_id):
    total = calculate_total(items)
    average = calculate_average_price(items)
    profile = get_user_profile(users, user_id)

    print(f"Processing {profile['name']}")
    print(f"Total: {total}")
    print(f"Average: {average}")

    return {
        "user": profile["name"],
        "total": total,
        "average": average
    }


if __name__ == "__main__":
    sample_items = [
        {"price": 10},
        {"price": 20}
    ]

    sample_users = [
        {"id": 1, "name": "Aisha"}
    ]

    run_job([], sample_users, 1)
