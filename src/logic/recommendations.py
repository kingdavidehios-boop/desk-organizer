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

        elif "headphones" in item:
            recommendations.append("Use a headphone stand or hook to keep your desk organized.")
        
        elif "microphone" in item:
            recommendations.append("Position your microphone where it is easy to reach without blocking your workspace.")
        
        elif "webcam" in item:
            recommendations.append("Position your webcam near eye level for a better viewing angle.")
        
        elif "speakers" in item:
            recommendations.append("Place your speakers evenly on your desk for balanced audio.")

        elif "desk lamp" in item:
            recommendations.append("Position your desk lamp to illuminate your workspace without causing screen glare.")
        
        elif "desk organizer" in item:
            recommendations.append("Use your desk organizer to keep small supplies sorted and accessible.")

    return (list(dict.fromkeys(recommendations)))

def generate_activity_recommendations(activity):
    recommendations = []

    if activity == "gaming":
        recommendations.append("Keep your gaming equipment organized and accessible.")
        recommendations.append("Consider using cable management to reduce clutter.")

    elif activity == "studying":
        recommendations.append("Keep your study materials organized and within reach.")
        recommendations.append("Maintain a clear workspace to reduce distractions.")

    elif activity == "programming":
        recommendations.append("Keep your keyboard and mouse comfortably positioned.")
        recommendations.append("Consider using a monitor stand for better screen positioning.")

    elif activity == "general":
        recommendations.append("Keep frequently used items within easy reach.")
        recommendations.append("Organize your desk to maintain a comfortable workspace.")

    else:
        recommendations.append("Choose an activity such as gaming, studying, programming, or general.")

    return recommendations