def winning_number(arr):
    win = [12, 36, 18, 59, 26, 54]
    set1 = set(arr)
    set2 = set(win)

    matches = set1.intersection(set2)
    
    if win == arr:
       print(f"Winning number {win}\nCongratulations {player} You win 1M!!")

    elif len(matches) > 0:
        print(f'Winning number {win}\nThe matches are {matches}\n You win {1000 * len(matches)}')

    else:
        print("No matches")


player = input("Enter name: ")
num1 = int(input("Enter 1st number: "))
num2 = int(input("Enter 2nd number: "))
num3 = int(input("Enter 3rd number: "))
num4 = int(input("Enter 4th number: "))
num5 = int(input("Enter 5th number: "))
num6 = int(input("Enter 6th number: "))

arr = [num1, num2, num3, num4, num5, num6]

winning_number(arr)