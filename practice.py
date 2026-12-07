# # Desk Organizer - Python Practice

# # Variables to store desk information
# desk_width = 48
# desk_depth = 24.5
# primary_activity = "Programming"
# has_laptop = True

# print("Desk width:", desk_width)
# print("Desk depth:", desk_depth)
# print("Primary activity:", primary_activity)
# print("Has laptop:", has_laptop)

# desk_color = "Black"
# number_of_monitors = 2
# has_desk_lamp = False

# print("Desk color:", desk_color)
# print("Number of monitors:", number_of_monitors)
# print("Has desk lamp:", has_desk_lamp)

# # Strings and Numbers Practice

# user_name = input("What is your name? ")
# desk_width = int(input("What is the width of your desk? "))
# monitor_width = int(input("What is the width of your monitor? "))

# remaining_space = desk_width - monitor_width
# print(f"Remaining desk space: {remaining_space} inches")

# if remaining_space >= 30:
#     print("You have plenty of desk space!")
# elif remaining_space >= 15:
#     print("You have a moderate amount of desk space.")
# else:
#     print("Your desk space is limited.")

# #Lists and Dictionaries Practice

# equipment = ["Monitor", "Keyboard", "Mouse", "Laptop"]
# print(equipment[0])  # Accessing the first item in the list
# equipment.append("Desk Lamp")  # Adding an item to the list
# print("Updated equipment list:", equipment)

# # Creating a dictionary to store desk information
# workspace = {
#     "desk_width": 60,
#     "desk_depth": 24,
#     "primary_activity": "Programming",
#     "has_laptop": True,
# }
# print(workspace["desk_width"])  # Accessing a value from the dictionary
# print(workspace["primary_activity"])  # Accessing another value from the dictionary
# workspace["desk_color"] = "Black"  # Adding a new key-value pair to the dictionary
# print("Updated workspace dictionary:", workspace)

# Loops Practice

#  # Loops Practice

# equipment = ["Monitor", "Keyboard", "Mouse", "Laptop", "Desk Lamp"]

# print("Your workspace equipment:")
# print(f"You have {len(equipment)} pieces of equipment")  # Printing the total number of items in the list

# for item in equipment:
#     print(f"- {item}")

# Functions Practice

# def calculate_space(desk_width, monitor_width):
#     remaining_space = desk_width - monitor_width
#     return remaining_space


# result1 = calculate_space(60, 24)
# result2 = calculate_space(40, 25)
# result3 = calculate_space(30, 20)

# print(f"Remaining space: {result1} inches")
# print(f"Remaining space: {result2} inches")
# print(f"Remaining space: {result3} inches")

try:
    desk_width = int(input("Enter the width of your desk:"))
    print(f"Your desk width is {desk_width} inches.")

except ValueError:
    print("Please enter a valid number.")
