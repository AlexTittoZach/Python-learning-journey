# membership operators
# in and not in

# my_dictionary={"patrick":"A grade","john":"C grade", "kevin":"F grade","Navomi":"B grade"}
#
# while True:
#     students = input("enter student name: ")
#
#     if students in my_dictionary:
#         print(f"{students} has a {my_dictionary[students]}")
#         break
#     else:
#         print(f"{students} is not in the list")

#
# email= input("your email  ")
#
# if "@" in email and "." in email:
#     print("Valid match")
# else:
#     print("Invalid match")



#                        LIST COMPREHENSION
#
# double=[]
# for x in range(1,11):
#     double.append(x*2)
# print(double)
#
# # [expression for value in iterable if conditon]
#
# double= [ x*2 for x in range(1,11)]
# print(double)


# numbers=[-1,2,-3,0,4,5,6,-7,8,9,13,-32,-15]
#
# positive_nums= [num for num in numbers if num>=0]
# negative_nums= [num for num in numbers if num<0]
# even_nums= [num for num in numbers if num%2==0]
# odd_nums= [num for num in numbers if num%2==1]
#
# print(odd_nums)


#                                MATCH-CASE STATEMENTS

#
# def day_name(day):
#     match(day):
#             case 1:
#                return "Monday"
#             case 2:
#                return "Tuesday"
#             case 3:
#                return "Wednesday"
#             case 4:
#                return "Thursday"
#             case 5:
#                 return "Friday"
#             case 6:
#                 return "Saturday"
#             case 7:
#                 return "Sunday"
#             case _:
#                 return "Unknown"
#
# print(day_name(1))
