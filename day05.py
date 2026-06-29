# principle=0
# rate = 0
# time = 0
#
# while principle <= 0:
#     principle = float(input("Enter the principle amount: "))
#     if principle <= 0:
#         print("Principle can't be less than or equal to zero")
#
# while rate <= 0:
#     rate = float(input("Enter the interest rate: "))
#     if rate <= 0:
#         print("Interest rate can't be less than or equal to zero")
#
# while time <= 0:
#     time = float(input("Enter the time: "))
#     if time <= 0:
#         print("time can't be less than or equal to zero")
#
# print(principle)
# print(rate)
# print(time)
#
# total=principle*pow((1+rate/100),time)
# print(f"total is {total:.2f}")


#
# principle=0
# rate = 0
# time = 0
# while principle <= 0:
#     principle = float(input("Enter the principle amount: "))
# while rate <= 0:
#     rate = float(input("Enter the interest rate: "))
# while time <= 0:
#     time = float(input("Enter the time: "))
# print(principle)
# print(rate)
# print(time)
# total=principle*pow((1+rate/100),time)
# print(f"total is {total:.2f}")

#
# principle=0
# rate = 0
# time = 0
#
# while True:
#     principle = float(input("Enter the principle amount: "))
#     if principle <= 0:
#         print("Principle can't be less than or equal to zero")
#     else:
#         break
#
# while True:
#     rate = float(input("Enter the interest rate: "))
#     if rate <= 0:
#         print("Interest rate can't be less than or equal to zero")
#     else:
#         break
#
# while True:
#     time = float(input("Enter the time: "))
#     if time <= 0:
#         print("time can't be less than or equal to zero")
#     else:
#         break
#
# print(principle)
# print(rate)
# print(time)
#
# total=principle*pow((1+rate/100),time)
# print(f"total is {total:.2f}")


#
# for x in reversed(range(1,21)):
#     if x==13:
#         break
#     else:
#         print(x)
#
#
# for x in reversed(range(1,21)):
#     if x==13:
#         continue
#     else:
#         print(x)



#     Count Down Timer
# import time
# my_time = int(input("Enter the time in seconds: "))
# for x in range(my_time,0,-1):
#     seconds = int(x % 60)
#     minutes = int(x / 60) % 60
#     hours = int(x / 3600)%60
#     print(f"{hours}:{minutes}:{seconds}")
#     time.sleep(1)
# print("TIME'S UP!")



# NESTED LOOPS

# for y in range(3):
#     for x in range(1,11):
#         print(x, end=" ")
#     print()


# Rectangle

# rows= int(input("enter the number of rows: "))
# columns= int(input("enter the number of columns: "))
# rec_made_of= input("enter any symbol: ")
#
# for y in range(rows):
#     for x in range(columns):
#         print(rec_made_of, end=" ")
#     print()


# columns=20
# rows=5
# rec_made_of="$"
# for y in range(rows):
#     for x in range(columns):
#         print(rec_made_of, end=" ")
#     print()

#                                   LISTS

# fruits = ["apple", "orange", "banana", "coconut"]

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