from service import route

while True:

    user = input("You > ")

    result = route(user)

    print(result)