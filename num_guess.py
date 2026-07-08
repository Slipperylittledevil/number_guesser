import random


class Guesser:

    def __init__(self, low=1, high=20):
        self.low = low
        self.high = high

        # The secret number the user must guess
        self.number = random.randint(low, high)

        # Five hint properties, each built by a private method at creation time
        self.parity = self.__calc_parity()
        self.factors = self.__calc_factors()
        self.multiples = self.__calc_multiples()
        self.larger = self.__calc_larger()
        self.smaller = self.__calc_smaller()

    # ---------- PRIVATE METHODS (calculate the hint properties) ----------

    def __calc_parity(self):
        return "even" if self.number % 2 == 0 else "odd"

    def __calc_factors(self):
        # Proper factors: numbers (other than 1 and itself) the number divides by
        return [n for n in range(2, self.number) if self.number % n == 0]

    def __calc_multiples(self):
        # Multiples of the number that still fit inside the range
        return [n for n in range(self.number * 2, self.high + 1, self.number)]

    def __calc_larger(self):
        pool = list(range(self.number + 1, self.high + 1))
        return random.choice(pool) if pool else None

    def __calc_smaller(self):
        pool = list(range(self.low, self.number))
        return random.choice(pool) if pool else None

    # ---------- HINT DELIVERY ----------

    def give_hint(self):
        category = random.choice(['a', 'b', 'c'])

        if category == 'a':                       # factors / multiples
            if self.factors and self.multiples:
                if random.choice([True, False]):
                    return f"One of my factors is {random.choice(self.factors)}."
                return f"One of my multiples is {random.choice(self.multiples)}."
            elif self.factors:
                return f"One of my factors is {random.choice(self.factors)}."
            elif self.multiples:
                return f"One of my multiples is {random.choice(self.multiples)}."
            else:
                return "I have no factors or multiples in range — that means I'm a prime number!"

        elif category == 'b':                     # larger / smaller
            if self.larger is not None and self.smaller is not None:
                if random.choice([True, False]):
                    return f"I'm smaller than {self.larger}."
                return f"I'm larger than {self.smaller}."
            elif self.larger is not None:
                return f"I'm smaller than {self.larger}."
            else:
                return f"I'm larger than {self.smaller}."

        else:                                     # parity
            return f"I'm an {self.parity} number." if self.parity == "even" \
                   else f"I'm an {self.parity} number."


def main():

    guesser = Guesser(1, 20)
    guesses_left = 4
    hints_left = 3

    print("Hi! I'm thinking of a number between 1 and 20.")
    print(f"You have {guesses_left} guesses. Type 'hint' anytime for a clue (up to {hints_left}).")

    while guesses_left > 0:

        user = input("Your guess: ").strip().lower()

        # ----- Hint request -----
        if user == "hint":
            if hints_left > 0:
                print(guesser.give_hint())
                hints_left -= 1
            else:
                print("Sorry, you're out of hints!")
            print(f"Guesses left: {guesses_left} | Hints left: {hints_left}")
            continue

        # ----- Guess -----
        try:
            guess = int(user)
        except ValueError:
            print("Please type a whole number, or 'hint'.")
            continue

        if guess == guesser.number:
            print("Correct! Congratulations, you guessed my number!")
            return

        guesses_left -= 1
        if guesses_left > 0:
            print("Wrong! Try again. (Type 'hint' if you need help.)")
            print(f"Guesses left: {guesses_left} | Hints left: {hints_left}")

    print(f"Out of guesses! My number was {guesser.number}. Better luck next time!")


main()
