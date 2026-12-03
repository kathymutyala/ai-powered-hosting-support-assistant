
def get_support_answer(question: str) -> str:
    question = question.lower()

    if "ssl" in question:
        return (
            "To enable SSL, open your hosting control panel, "
            "navigate to the SSL section, and activate the "
            "certificate for your domain."
        )

    elif "domain" in question:
        return (
            "To connect your domain, update its DNS records "
            "with the nameservers provided by your hosting provider."
        )

    elif "password" in question:
        return (
            "You can reset your hosting account password "
            "through the account login page."
        )

    else:
        return (
            "Sorry, I don't have enough information to answer "
            "your question. Please contact hosting support."
        )
