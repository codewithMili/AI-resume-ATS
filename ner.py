import re

def extract_email(text):
    email = re.findall(r'\S+@\S+', text)

    if email:
        return email[0]

    return "Not Found"


def extract_phone(text):
    phone = re.findall(r'\d{10}', text)

    if phone:
        return phone[0]

    return "Not Found"
