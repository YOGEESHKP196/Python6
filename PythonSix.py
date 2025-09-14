# Are you Elegebel for voting
age = int(input('Enter your age: '))
if age > 18:
    print('You are Elegebel for voting')
elif age==18:
    conf = input("Do you have voter ID: ")
    if conf == "yes":
        print('You can vote')
    elif conf == "No":
        print('You are not elegebel for voting')
    else:
        print("Invaled in put")
else:
    print("Not Elegabel for voting")
    