
import tkinter as tk
import tkinter.ttk as ttk
from src.data.storage import save_preferences, load_preferences

from src.logic.recommendations import (
    calculate_remaining_space,
    evaluate_desk_space,
    generate_recommendations,
    generate_activity_recommendations,
    generate_equipment_recommendations
)


def create_main_window():
    # Create the main Tkinter window
    root = tk.Tk()

    root.title("Desk Organizer")
    root.geometry("1000x700")
    root.minsize(800, 600)
    root.configure(bg="#F4F6FA")

    # Application heading
    header = tk.Frame(root, bg="#F4F6FA")
    header.pack(fill="x", padx=40, pady=(30, 20))

    title = tk.Label(
        header,
        text="Desk Organizer",
        font=("Segoe UI", 26, "bold"),
        bg="#F4F6FA",
        fg="#172033"
    )
    title.pack(anchor="w")

    subtitle = tk.Label(
        header,
        text="Create a more organized and productive workspace.",
        font=("Segoe UI", 11),
        bg="#F4F6FA",
        fg="#667085"
    )
    subtitle.pack(anchor="w", pady=(5, 0))

    # Main content card
    main_card = tk.Frame(
        root,
        bg="white",
        padx=25,
        pady=25
    )
    main_card.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=10
    )

    card_title = tk.Label(
        main_card,
        text="Workspace Setup",
        font=("Segoe UI", 18, "bold"),
        bg="white",
        fg="#172033"
    )
    card_title.pack(anchor="w")

    card_description = tk.Label(
        main_card,
        text="Enter your workspace details to receive personalized recommendations.",
        font=("Segoe UI", 10),
        bg="white",
        fg="#667085"
    )
    card_description.pack(anchor="w", pady=(8, 20))

    # Workspace input form
    form_frame = tk.Frame(main_card, bg="white")
    form_frame.pack(fill="x", pady=10)

    # Desk width
    desk_label = tk.Label(
        form_frame,
        text="Desk Width (inches)",
        font=("Segoe UI", 10, "bold"),
        bg="white",
        fg="#344054"
    )
    desk_label.grid(row=0, column=0, sticky="w", pady=8)

    desk_width_entry = ttk.Entry(form_frame, width=35)
    desk_width_entry.grid(row=1, column=0, sticky="w", pady=(0, 15))

    # Monitor width
    monitor_label = tk.Label(
        form_frame,
        text="Monitor Width (inches)",
        font=("Segoe UI", 10, "bold"),
        bg="white",
        fg="#344054"
    )
    monitor_label.grid(row=2, column=0, sticky="w", pady=8)

    monitor_width_entry = ttk.Entry(form_frame, width=35)
    monitor_width_entry.grid(row=3, column=0, sticky="w", pady=(0, 15))

    # Primary activity
    activity_label = tk.Label(
        form_frame,
        text="Primary Activity",
        font=("Segoe UI", 10, "bold"),
        bg="white",
        fg="#344054"
    )
    activity_label.grid(row=4, column=0, sticky="w", pady=8)

    activity_var = tk.StringVar(value="Select an activity")

    activity_dropdown = ttk.Combobox(
        form_frame,
        textvariable=activity_var,
        values=["Gaming", "Studying", "Programming", "General"],
        state="readonly",
        width=32
    )
    activity_dropdown.grid(row=5, column=0, sticky="w", pady=(0, 15))

    # Equipment input
    equipment_label = tk.Label(
        form_frame,
        text="Desk Equipment",
        font=("Segoe UI", 10, "bold"),
        bg="white",
        fg="#344054"
    )
    equipment_label.grid(row=6, column=0, sticky="w", pady=8)

    equipment_entry = ttk.Entry(form_frame, width=35)
    equipment_entry.grid(row=7, column=0, sticky="w", pady=(0, 10))

    equipment_listbox = tk.Listbox(
        form_frame,
        height=4,
        width=35,
        font=("Segoe UI", 10)
    )
    equipment_listbox.grid(row=8, column=0, sticky="w", pady=5)

    equipment_items = []

    # Feedback message
    status_label = tk.Label(
        main_card,
        text="Enter your workspace information to get started.",
        font=("Segoe UI", 10),
        bg="white",
        fg="#667085"
    )
    status_label.pack(anchor="w", pady=10)

    # Recommendation results
    results_label = tk.Label(
        main_card,
        text="",
        font=("Segoe UI", 10),
        bg="white",
        fg="#344054",
        justify="left",
        anchor="w",
        wraplength=850
    )
    results_label.pack(fill="x", anchor="w", pady=10)

    # Add equipment to the list
    def add_equipment():
        item = equipment_entry.get().strip()

        if not item:
            status_label.config(
                text="Please enter an equipment name.",
                fg="#DC2626"
            )
            return

        equipment_items.append(item)
        equipment_listbox.insert(tk.END, item)
        equipment_entry.delete(0, tk.END)

        status_label.config(
            text=f"{item} added successfully.",
            fg="#16A34A"
        )

    # Remove selected equipment from the list
    def remove_equipment():
        selected_items = equipment_listbox.curselection()

        if not selected_items:
            status_label.config(
                text="Select an item to remove.",
                fg="#DC2626"
            )
            return

        for index in reversed(selected_items):
            equipment_items.pop(index)
            equipment_listbox.delete(index)

        status_label.config(
            text="Selected equipment removed.",
            fg="#16A34A"
        )

    # Equipment buttons
    add_button = ttk.Button(
        form_frame,
        text="Add Equipment",
        command=add_equipment
    )
    add_button.grid(row=7, column=1, padx=10, sticky="w")

    remove_button = ttk.Button(
        form_frame,
        text="Remove Selected",
        command=remove_equipment
    )
    remove_button.grid(row=8, column=1, padx=10, sticky="w")

    # Load previously saved workspace preferences
    def load_saved_workspace():
        preferences = load_preferences()

        if not preferences:
            return


        desk_width = preferences.get("desk_width", "")
        monitor_width = preferences.get("monitor_width", "")
        activity = preferences.get("activity", "")
        saved_equipment = preferences.get("equipment", [])

        desk_width_entry.insert(0, str(desk_width))
        monitor_width_entry.insert(0, str(monitor_width))

        if activity in ["Gaming", "Studying", "Programming", "General"]:
            activity_var.set(activity)

        if isinstance(saved_equipment, list):
            for item in saved_equipment:
                equipment_items.append(item)
                equipment_listbox.insert(tk.END, item)

        status_label.config(
            text="Your previously saved workspace has been loaded.",
            fg="16A34A"
        )
    # Validate workspace information and generate recommendations
    def submit_workspace():
        try:
            desk_width = float(desk_width_entry.get())
            monitor_width = float(monitor_width_entry.get())

        except ValueError:
            status_label.config(
                text="Please enter valid desk and monitor measurements.",
                fg="#DC2626"
            )
            return

        if desk_width <= 0 or monitor_width <= 0:
            status_label.config(
                text="Measurements must be greater than zero.",
                fg="#DC2626"
            )
            return

        if desk_width > 200 or monitor_width > 100:
            status_label.config(
                text="Please enter realistic measurements.",
                fg="#DC2626"
            )
            return

        if monitor_width >= desk_width:
            status_label.config(
                text="Your monitor must be narrower than your desk.",
                fg="#DC2626"
            )
            return

        activity = activity_var.get()

        if activity not in ["Gaming", "Studying", "Programming", "General"]:
            status_label.config(
                text="Please select your primary activity.",
                fg="#DC2626"
            )
            return

        # Save the current workspace preferences
        preferences = {
            "desk_width": desk_width,
            "monitor_width": monitor_width,
            "activity": activity,
            "equipment": equipment_items
        }

        try:
            save_preferences(preferences)
            preferences_saved = True


        except OSError:
            preferences_saved = False

        # Calculate available desk space
        remaining_space = calculate_remaining_space(
            desk_width,
            monitor_width
        )

        # Generate recommendations
        space_status = evaluate_desk_space(remaining_space)

        space_recommendations = generate_recommendations(
            remaining_space
        )

        activity_recommendations = generate_activity_recommendations(
            activity.lower()
        )

        equipment_recommendations = generate_equipment_recommendations(
            equipment_items
        )

        # Combine recommendations into one display
        result_text = (
            f"Remaining Desk Space: {remaining_space} inches\n\n"
        )

        result_text += f"{space_status}\n\n"
        result_text += "Workspace Recommendations:\n"

        for recommendation in space_recommendations:
            result_text += f"• {recommendation}\n"

        result_text += "\nActivity Recommendations:\n"

        for recommendation in activity_recommendations:
            result_text += f"• {recommendation}\n"

        result_text += "\nEquipment Recommendations:\n"

        if equipment_recommendations:
            for recommendation in equipment_recommendations:
                result_text += f"• {recommendation}\n"
        else:
            result_text += "No equipment-specific recommendations yet.\n"

        # Display results
        if preferences_saved:
            status_label.config(
                text = "Recommedations generated and preferences saved",
                fg="#16A34A"
            )
        else:
            status_label.config(
                text="Recommendations generated, but preferences could not be saved.",
                fg="#DC2626"
            )

            results_label.config(text=result_text)

    # Generate recommendations button
    submit_button = tk.Button(
        main_card,
        text="Generate Recommendations",
        font=("Segoe UI", 11, "bold"),
        bg="#3157D5",
        fg="white",
        activebackground="#2445B5",
        activeforeground="white",
        relief="flat",
        padx=20,
        pady=12,
        cursor="hand2",
        command=submit_workspace
    )
    submit_button.pack(anchor="w", pady=15)

    load_saved_workspace()

    # Keep the application running
    root.mainloop()
