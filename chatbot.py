import re
import json

# Load FAQ dataset
try:
    with open("sample_faq.json", "r", encoding="utf-8") as file:
        faq_data = json.load(file)

except FileNotFoundError:
    print("Error: sample_faq.json file not found.")
    faq_data = {"greetings": [], "faqs": []}

except json.JSONDecodeError:
    print("Error: Invalid JSON file.")
    faq_data = {"greetings": [], "faqs": []}
# Business information
business_info = {
    "hours": "We operate Monday through Friday from 9:00 AM to 6:00 PM IST.",
    "location": "Our store is located in Tirupati, Andhra Pradesh.",
    "contact": "You can contact us at support@example.com.",
    "delivery": "Delivery usually takes 3-5 business days.",
    "payment": "We accept UPI, debit cards, credit cards and cash."
}

# Product FAQs
product_faqs = {
    "price": "Our product prices depend on the selected item.",
    "return": "Products can be returned within 7 days of purchase.",
    "warranty": "We provide a 1-year warranty on selected products.",
    "discount": "We offer special discounts during festival seasons."
}
# Normalize user input
def normalize_input(user_input):
    return user_input.lower().strip()

# Identify multiple intents
def identify_intents(message):

    patterns = {
        "greeting": r"\b(hi|hello|hey)\b",
        "hours": r"\b(hours|timing|open|close)\b",
        "location": r"\b(location|address|where)\b",
        "contact": r"\b(contact|phone|email|support)\b",
        "delivery": r"\b(delivery|shipping|deliver)\b",
        "payment": r"\b(payment|pay|upi|cash|card)\b",
        "price": r"\b(price|cost|rate)\b",
        "return": r"\b(return|refund|exchange)\b",
        "warranty": r"\b(warranty|guarantee)\b",
        "discount": r"\b(discount|offer|coupon)\b"
    }

    detected = []

    for intent, pattern in patterns.items():
        if re.search(pattern, message):
            detected.append(intent)

    return detected


# Search FAQs from JSON dataset
def find_faq_responses(message):

    responses = []

    stop_words = {
        "what", "are", "your", "how", "do", "i",
        "the", "is", "when", "will", "my", "a"
    }

    for faq in faq_data.get("faqs", []):

        question = faq["question"].lower()

        words = re.findall(r"\b[a-z]+\b", question)

        keywords = set(
            word for word in words
            if word not in stop_words
        )


        matched = sum(
            1 for word in keywords
            if re.search(r"\b" + re.escape(word) + r"\b", message)
        )

        if keywords and matched >= (len(keywords) + 1) // 2:
            responses.append(faq["answer"])

    return responses


# Generate chatbot response
def get_response(user_input):

    message = normalize_input(user_input)

    if not message:
        return "Please enter a message."

    # Exit commands
    if re.fullmatch(r"(bye|exit|quit)", message):
        return "Thank you for chatting with us. Goodbye!"

    responses = []

    # Check greetings from JSON
    for greeting in faq_data.get("greetings", []):
        if re.search(r"\b" + re.escape(greeting) + r"\b", message):
            responses.append(
                "Hello! Welcome to our customer support."
            )
            break

    # Identify other intents
    intents = identify_intents(message)

    for intent in intents:

        if intent == "greeting":
            continue

        elif intent in business_info:
            responses.append(business_info[intent])

        elif intent in product_faqs:
            responses.append(product_faqs[intent])

    # Search questions from JSON dataset
    faq_responses = find_faq_responses(message)

    for answer in faq_responses:
        if answer not in responses:
            responses.append(answer)

    # Fallback response
    if not responses:
        return (
            "Sorry, I didn't understand your question. "
            "Please ask about our services, internship projects "
            "or certificates."
        )

    return "\n".join(responses)


# Main chatbot function
def start_chatbot():

    print("=" * 45)
    print("       WELCOME TO CHATBOT ASSISTANT")
    print("=" * 45)

    print("Bot: Hello! How can I help you today?")
    print("Bot: Type 'bye', 'exit' or 'quit' to end.")

    while True:

        try:
            user_input = input("\nYou: ")

            response = get_response(user_input)

            print("Bot:", response)

            if re.fullmatch(
                r"(bye|exit|quit)",
                normalize_input(user_input)
            ):
                break

        except KeyboardInterrupt:
            print("\nBot: Chat ended. Have a nice day!")
            break

        except Exception as error:
            print("Bot: Something went wrong. Please try again.")


# Run chatbot
if __name__ == "__main__":
    start_chatbot()
