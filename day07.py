
                                # dictionary

# capitals={"USA":"WASHINGTON D.C",
#           "INDIA":"NEW DELHI",
#           "RUSSIA":"MOSCOW",
#           "CHINA":"BEIJING"}

# print(capitals.get("USA"))
# print(capitals.get("MOSCOW"))
# print(capitals.pop("INDIA")
# capitals.popitem()
# print(capitals)


# key_alone=capitals.keys()
# for key in key_alone:
#     print(key)
# print()
# value_alone=capitals.values()
# for value in value_alone:
#     print(value)
# print()
# items=capitals.items()
# for key,value in items:
#     print(f"{key} : {value}")
#


#               concession stand program
#
# menu = {
#     "pizza": 3.00,
#     "nachos": 4.50,
#     "popcorn": 6.00,
#     "fries": 2.50,
#     "chips": 1.00,
#     "pretzel": 3.50,
#     "soda": 3.00,
#     "lemonade": 4.25 }
#
#
# cart = []
# total = 0
#
# for key, value in menu.items():
#     print(f"{key:10}: ${value:.2f}")
#
# while True:
#     food = input("Select an item (q to quit): ").lower()
#
#     if food == "q":
#         break
#
#     elif menu.get(food) is not None:
#         cart.append(food)
#     else:
#         print("That item is not on the menu.")
#
# for x in cart:
#     total=total+ menu.get(x)
#     print()
# print(x)
# print(f"Total: ${total:.2f}")

#           PYTHON NUMBER GUESSING GAME

# import random
#
# lowest_num = 1
# highest_num = 100
# answer = random.randint(lowest_num, highest_num)
# guesses = 0
# print("Python Number Guessing Game")
# print(f"Select a number between {lowest_num} and {highest_num}")
#
# while True:
#     guess = input("Enter your guess: ")
#     if guess.isdigit():
#         guess = int(guess)
#         guesses += 1
#
#         if guess < lowest_num or guess > highest_num:
#             print("That number is out of range")
#             print(f"Please select a number between {lowest_num} and {highest_num}")
#
#         elif guess < answer:
#             print("Too low! Try again!")
#
#         elif guess > answer:
#             print("Too high! Try again!")
#
#         else:
#             print(f"CORRECT! The answer was {answer}")
#             print(f"Number of guesses: {guesses}")
#             break
#
#     else:
#         print("Invalid guess")
#         print(f"Please select a number between {lowest_num} and {highest_num}")



