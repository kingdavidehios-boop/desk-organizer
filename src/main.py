from src.logic.recommendations import (
    calculate_remaining_space,
    evaluate_desk_space,
    generate_recommendations,
    generate_equipment_recommendations,
    generate_activity_recommendations
)


def main():
    try:
        desk_width = float(input("What is the width of your desk (inches): "))
        monitor_width = float(input("What is the width of your monitor (inches): "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if desk_width <= 0 or monitor_width <= 0:
        print("Measurements must be greater than zero.")
        return

    if desk_width > 200 or monitor_width > 100:
        print("Please enter realistic desk and monitor measurements.")
        return

    if monitor_width >= desk_width:
        print("Your monitor must be narrower than your desk.")
        return

    remaining_space = calculate_remaining_space(
        desk_width, monitor_width
    )

    recommendation = evaluate_desk_space(remaining_space)
    
    suggestions = generate_recommendations(remaining_space)
   
    print("===== DESK ORGANIZER =====")
    print(f"Desk width: {desk_width:g} inches")
    print(f"Monitor width: {monitor_width:g} inches")
    print(f"Remaining space: {remaining_space:g} inches")
    print(f"Recommendation: {recommendation}")

    print("\nPersonalized Workspace Suggestions:")
    
    for suggestion in suggestions:
        print(f"- {suggestion}")

    valid_activities = ["gaming", "studying", "programming", "general"]

    while True:
        activity = input(
        "What do you mainly use your desk for? "
        "(Gaming, Studying, Programming, or General): "
    ).strip().lower()

        if activity in valid_activities:
            break

        print("Invalid activity. Please choose gaming, studying, programming, or general.")

    print("\nActivity-Based Suggestions:")
    activity_suggestions = generate_activity_recommendations(activity)
    for suggestion in activity_suggestions:
        print(f"- {suggestion}")
    
    equipment = []

    try:
        number_of_items = int(
    input("How many pieces of equipment do you use? ")
)
        if number_of_items < 0:
            print("Please enter zero or a positive number.")
            return

        if monitor_width >= desk_width:
            print("Your monitor must be narrower than your desk.")
            return
        
    except ValueError:
        print("Please enter a valid whole number.")
        return
    
    valid_equipment = [
    "monitor",
    "keyboard",
    "mouse",
    "laptop",
    "computer",
    "desk lamp",
    "headphones",
    "microphone",
    "webcam",
    "speaker",
    "speakers",
    "desk organizer"
]

    for i in range(number_of_items):
        while True:
            item = input("Enter the name of equipment item: ").strip().lower()

            if any(valid_item in item for valid_item in valid_equipment):
                if item in equipment:
                    print("You already entered that equipment. Try something else.")
                    continue

                equipment.append(item)
                break

            print("Equipment not recognized. Please try again.")
    
    print("\nYour Workspace Equipment:")

    if equipment:
        for index, item in enumerate(equipment, start=1):
            print(f"{index}. {item.title()}")
    else:
        print("No equipment items were entered.")

    equipment_suggestions = generate_equipment_recommendations(equipment)

    print("\nEquipment Organization Suggestions:")

    if equipment_suggestions:
        for suggestion in equipment_suggestions:
            print(f"- {suggestion}")
    else:
        print("No equipment-specific recommendations available.")

    print("\n===== WORKSPACE ANALYSIS COMPLETE =====")
    print("Your workspace recommendations have been generated.")
    print(f"Remaining desk space: {remaining_space:g} inches")
    print(f"Equipment items analyzed: {len(equipment)}")
    print(f"Primary activity: {activity.title()}")

if __name__ == "__main__":
    main()
