# fruits = {"apple", "orange", "banana", "coconut"}

# print(dir(fruits))
# print(help(fruits))
# print(len(fruits))
# print("pineapple" in fruits)
# fruits[0] = "pineapple"
# fruits.append("pineapple")
# fruits.remove("apple")
# fruits.insert(0, "pineapple")
# fruits.sort()
# fruits.reverse()
# fruits.clear()
# print(fruits.index("apple"))
# print(fruits.count("banana"))
# print(fruits)

# fruits.pop()
# fruits.clear()
# print(fruits)


                    # TUPLE
# fruits = ("apple", "orange", "banana", "coconut")

# for fruit in fruits:
#     print(fruit, end=" ")
#
# fruits.index("apple")
# # fruits= print(fruits.count("apple"))
# print(fruits)




#                 SHOPPPING CART PROGRAM


#
# foods = []
# prices = []
# total = 0
#
# while True:
#     food = input("Enter a food to buy (q to quit): ")
#     if food.lower() == "q":
#         break
#     else:
#         price = float(input(f"Enter the price of a {food}: $"))
#         foods.append(food)
#         prices.append(price)
#
# print("------ YOUR CART ------")
#
# for x in foods:
#     print(x, end=" ")
#
# print()
#
# for y in prices:
#     print(y, end=" ")
# print("\n Total of prices= ", sum(prices))



#                               2D LIST

# fruits =            ["apple", "orange", "banana", "coconut"]
# vegetables =        ["celery", "carrots", "potatoes"]
# meats =             ["chicken", "fish", "turkey"]
#
# groceries = [fruits, vegetables, meats]
#
# print(groceries[2][2])

#
# groceries = [["apple", "orange", "banana", "coconut"],
#              ["celery", "carrots", "potatoes"],
#              ["chicken", "fish", "turkey"]]
#
# for collection in groceries:
#     for item in collection:
#         print(item, end=" ")
#     print()

#                                   2D KEYPAD
#
# num_pad = (
#     (1, 2, 3),
#     (4, 5, 6),
#     (7, 8, 9),
#     ("*", 0, "#"))
#
# for x in num_pad:
#     for y in x:
#         print(y, end=" ")
#     print()



#               PYTHON QUIZ GAME
#
# questions = (
#     "How many elements are in the periodic table?: ",
#     "Which animal lays the largest eggs?: ",
#     "What is the most abundant gas in Earth's atmosphere?: ",
#     "How many bones are in the human body?: ",
#     "Which planet in the solar system is the hottest?: "
# )
#
# options = (
#     ("A. 116", "B. 117", "C. 118", "D. 119"),
#     ("A. Whale", "B. Crocodile", "C. Elephant", "D. Ostrich"),
#     ("A. Nitrogen", "B. Oxygen", "C. Carbon-Dioxide", "D. Hydrogen"),
#     ("A. 206", "B. 207", "C. 208", "D. 209"),
#     ("A. Mercury", "B. Venus", "C. Earth", "D. Mars")
# )
#
# answers = ("C","D","A","A","B")
# guesses = []
# score = 0
# question_num=0
#
# for x in questions:
#     print(".........................................................")
#     print(x)
#     for y in options[question_num]:
#         print(y)
#
#
#     guess=input("Enter your guess(A,B,C,D): ").upper()
#     guesses.append(guess)
#     if guess ==  answers[question_num]:
#         score=score+1
#         print("You guessed correctly!")
#     else:
#         print("Wrong Answer!")
#         print(f"{answers[question_num]} is the correct answer!")
#
#     question_num +=1
#
# score = int(score/len(questions)*100)
# print(f"Your score is {score}%")


