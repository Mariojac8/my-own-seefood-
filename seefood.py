# App question: Is it a sport?
training_data = ["basketball", "baseball", "tennis", "volleyball", "hockey"]

def see_sport(item):
    if item.lower() in training_data:
        return "Sport!"
    elif item.lower() == "soccer":
        return "Soccer!"
    else:
        return "Not a sport!"

item = input("Enter an item: ")
print(see_sport(item))

# Test cases
print(see_sport("basketball"))  
print(see_sport("pizza"))       
print(see_sport("SOCCER"))      