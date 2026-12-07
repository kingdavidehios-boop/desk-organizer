from src.logic.recommendations import (
    calculate_remaining_space,
    evaluate_desk_space,
    generate_recommendations,
    generate_equipment_recommendations
)


def main():
    try:
        desk_width = int(input("What is the width of your desk (inches): "))
        monitor_width = int(input("What is the width of your monitor (inches): "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if desk_width <= 0 or monitor_width <= 0:
        print("Measurements must be greater than zero.")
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
    print(f"Desk width: {desk_width} inches")
    print(f"Monitor width: {monitor_width} inches")
    print(f"Remaining space: {remaining_space} inches")
    print(f"Recommendation: {recommendation}")

    print("\nPersonalized Workspace Suggestions:")
    
    for suggestion in suggestions:
        print(f"- {suggestion}")

    equipment = []

    try:
        number_of_items = int(input("How many pieces of equipment do you use?"))

        if number_of_items < 0:
            print("Please enter zero or a positive number.")
            return
        
    except ValueError:
        print("Please enter a valid whole number.")
        return
    
    for i in range(number_of_items):
        item = input(f"Enter the name of equipment item: ")
        equipment.append(item)

    print("\nYour Workspace Equipment:")

    for item in equipment:
        print(f"- {item}")

    equipment_suggestions = generate_equipment_recommendations(equipment)

    print("\nEquipment Organization Suggestions:")

    for suggestion in equipment_suggestions:
        print(f"- {suggestion}")

    print("\n===== WORKSPACE ANALYSIS COMPLETE =====")
    print("Your workspace recommendations have been generated.")
    print(f"Remaining desk space: {remaining_space} inches")
    print(f"Equipment items analyzed: {len(equipment)}")

if __name__ == "__main__":
    main()
