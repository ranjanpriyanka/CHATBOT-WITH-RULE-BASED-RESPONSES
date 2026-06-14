import re
import random

class SimpleChatBot:
    def __init__(self, name="Bot"):
        self.name = name
        # Rules: list of (pattern, [possible responses])
        self.rules = [
            (r'.*\b(hi|hello|hey)\b.*',
             ["Hello! How can I help you today?", "Hi there!", "Hey! What's up?"]),

            (r'.*\bhow are you\b.*',
             ["I'm just a program, but I'm doing great! How about you?",
              "Doing well, thanks for asking!"]),

            (r'.*\bname\b.*',
             [f"My name is {self.name}. What's yours?"]),

            (r'.*\b(bye|goodbye|exit|quit)\b.*',
             ["Goodbye! Have a great day!", "See you later!", "Bye! Take care."]),

            (r'.*\b(thank you|thanks)\b.*',
             ["You're welcome!", "No problem at all!", "Anytime!"]),

            (r'.*\bweather\b.*',
             ["I can't check live weather, but I hope it's nice where you are!"]),

            (r'.*\b(help|assist)\b.*',
             ["I can chat about simple things. Try asking my name, saying hello, or asking how I am."]),

            (r'.*\b(your age|how old are you)\b.*',
             ["I don't have an age, I'm just code!"]),

            (r'.*\b(\d+)\s*\+\s*(\d+)\b.*',
             None),  # handled specially below
        ]

        self.default_responses = [
            "I'm not sure I understand. Could you rephrase that?",
            "Interesting... tell me more.",
            "I don't have a response for that yet.",
            "Hmm, can you say that differently?"
        ]

    def get_response(self, user_input):
        text = user_input.lower().strip()

        # Special case: simple addition
        match = re.match(r'.*\b(\d+)\s*\+\s*(\d+)\b.*', text)
        if match:
            a, b = int(match.group(1)), int(match.group(2))
            return f"{a} + {b} = {a + b}"

        for pattern, responses in self.rules:
            if responses is None:
                continue
            if re.match(pattern, text):
                return random.choice(responses)

        return random.choice(self.default_responses)

    def run(self):
        print(f"{self.name}: Hello! Type 'bye' or 'exit' to end the conversation.")
        while True:
            user_input = input("You: ")
            if not user_input.strip():
                continue
            response = self.get_response(user_input)
            print(f"{self.name}: {response}")
            if re.match(r'.*\b(bye|goodbye|exit|quit)\b.*', user_input.lower()):
                break


if __name__ == "__main__":
    bot = SimpleChatBot(name="ChatBot")
    bot.run()
