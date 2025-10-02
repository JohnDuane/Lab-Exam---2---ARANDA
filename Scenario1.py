class MatingGame:
    def __init__(self, yourName, partner_name):
        self.yourName = yourName.replace(" ", "").lower()
        self.partnername = partnername.replace(" ", "").lower()

    def calculate_remaining_characters(self):
        your_name_chars = list(self.yourName)
        partner_name_chars = list(self.partnername)

        for char in your_name_chars[:]:
            if char in partner_name_chars:
                your_name_chars.remove(char)
                partner_name_chars.remove(char)

        return "".join(your_name_chars), "".join(partner_name_chars)

    def calculate_relationship(self):
        your_remaining, partner_remaining = self.calculate_remaining_characters()
        your_count = len(your_remaining)
        partner_count = len(partner_remaining)
        total_sum = your_count + partner_count

        if total_sum == 0:
            return (
                your_remaining,
                partner_remaining,
                your_count,
                partner_count,
                total_sum,
                "Not Compatible! </3",
            )

        flames = ['F', 'L', 'A', 'M', 'E', 'S']
        while len(flames) > 1:
            idx = (total_sum % len(flames)) - 1
            if idx >= 0:
                flames = flames[idx + 1:] + flames[:idx]
            else:
                flames.pop()

        flames_result = {
            "F": "Friendship",
            "L": "Friendship",
            "A": "Friendship",
            "M": "Marriage",
            "E": "Friendship",
            "S": "Not Compatible! </3",
        }
        return (
            your_remaining,
            partner_remaining,
            your_count,
            partner_count,
            total_sum,
            flames_result[flames[0]],
        )


while True:
    yourName = input("\nYour name: ")
    partnername = input("Crush name: ")

    game = MatingGame(yourName, partnername)
    (your_remaining, partner_remaining, your_count, partner_count, total_sum, relationship) = game.calculate_relationship()

    print("\n----------------------------------------")
    print(f"\nYour name remaining: {your_remaining}")
    print(f"Crush name remaining: {partner_remaining}")
    print(f"Count remaining [your name]: {your_count}")
    print(f"Count remaining [crush]: {partner_count}")
    print(f"Sum: {total_sum}")
    print(f"Relationship: {relationship}")
    print("\n----------------------------------------")


    retry = int(input("\nWould you like to try again? \n[1]NO\nPress anything to play again: "))

    if retry == 1:
        print("Exiting the program")
        break

