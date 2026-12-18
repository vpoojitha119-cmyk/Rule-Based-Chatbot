# Rule-Based Interactive Terminal Assistant

## Project Description
A Python-based rule-driven conversational chatbot that recognizes user intents using keywords and regular expressions. It provides customer support responses and answers frequently asked questions using a JSON dataset.

## Features
- Greeting recognition
- Business hours information
- Product FAQs
- Internship project submission information
- Certificate-related queries
- Multi-intent recognition
- Regular expression matching
- Input normalization
- JSON dataset integration
- Fallback responses for unknown queries
- Exit commands (bye, exit, quit)
- Error handling

## Technologies Used
- Python 3
- Regular Expressions (re)
- JSON

## Project Structure

```text
Rule-Based-Chatbot/
├── chatbot.py
├── sample_faq.json
└── README.md
```

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
py chatbot.py
```

## Sample Queries
- Hello
- What are your hours of operation?
- How do I submit my internship project?
- When will I receive my certificate?
- Tell me about delivery and payment.
- What is your return policy?

## Sample FAQ Dataset
The chatbot loads greetings, questions and answers from `sample_faq.json`.

## Author
Govindu Gari Poojitha