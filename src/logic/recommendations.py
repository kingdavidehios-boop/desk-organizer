def calculate_remaining_space(desk_width, monitor_width):
    remaining_space = desk_width - monitor_width
    return remaining_space

def evaluate_desk_space(remaining_space):
    if remaining_space >= 30:
        return "You have plenty of desk space!"
    elif remaining_space >= 15:
        return "You have a moderate amount of desk space."
    else:
        return "Your desk space is limited."

def generate_recommendations(remaining_space):
    recommendations = []

    if remaining_space >= 30:
        recommendations.append("You have room for additional desk accessories.")
        recommendations.append("Consider adding a desk lamp or storage organizer.")
        
    elif remaining_space >= 15:
        recommendations.append("Keep frequently used equipment within reach.")
        recommendations.append("Consider using a compact desk organizer.")

    else:
        recommendations.append("Your workspace is limited.")
        recommendations.append("Consider using vertical storage.")
        recommendations.append("Keep only essential equipment on your desk.")
    
    return recommendations

def generate_equipment_recommendations(equipment):
    recommendations = []

    for item in equipment:
        item = item.lower()

        if "monitor" in item:
            recommendations.append("Consider using a monitor stand.")

        elif "keyboard" in item:
            recommendations.append("Keep your keyboard in an accessible position.")

        elif "mouse" in item:
            recommendations.append("Keep enough room beside your keyboard for mouse movement.")

        elif "laptop" in item or "computer" in item:
            recommendations.append("Keep your computer in a well-ventilated area.")

    return recommendations 