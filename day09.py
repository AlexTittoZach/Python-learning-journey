# function and return
#
# def create_name(first,last):
#     last=last.capitalize()
#     first=first.capitalize()
#     return first+" "+last
# full_name=create_name("kevin","debruyne")
# print(full_name)


# DEFAULT ARGUMENTS

# import time
# def count(end,start=0):
#     for x in range(start,end*12):
#         print(x)
#         time.sleep(0.51)
#     print("DONE")
# count(30)

# Keyword argument

# def hello(greeting, title, first, last):
#     print(f"{greeting} {title}{first} {last}")
#
# hello("Hello", "Mr. ", last="John", first="James")

    # def get_phone(country, area, first, last):
#     return f"{country}-{area}-{first}-{last}"
#
# phone_num = get_phone(country=1, area=123, first=456, last=7890)
#
# print(phone_num)

# ArbitraRY arguments


# def add(*args):
#     total = 0
#     for arg in args:
#         total +=arg
#     return print(total)
#
# add(1,2,3,4,5,6)


def street_address(*args, **kwargs):

    for arg in args:
        print(arg,end=" ")
    print()
    for key,value in kwargs.items():
        print(f"{key}:{value}")

street_address("Hello","My", "name","is","Alex","Titto", street="123 Fake St.", city= "Detroit", state="MI", zip="54321")


