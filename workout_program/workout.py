import os
import mysql.connector
from dotenv import load_dotenv
import tkinter as tk
from tkinter import Frame, Label, Button, Entry
from datetime import datetime 

# Main
def main():
    root = tk.Tk()
    frame_main = Frame(root)
    root.option_add("*Font", "Helvetica 16")
    frame_main.master.title("Workout")
    frame_main.pack(padx=3, pady=3, fill = tk.BOTH, expand=True)
    setup_username(frame_main)
    frame_main.mainloop()

# Creates a connection object to the database
def get_db_connection():
    load_dotenv()
    connect = mysql.connector.connect(user=os.getenv("DB_USER"),
                                database=os.getenv("DB_NAME"),
                                password=os.getenv("DB_PASSWORD"),
                                host=os.getenv("DB_HOST"))
    cursor = connect.cursor()
    return cursor, connect


''' FRAME SETUP FUNTIONS '''
# Clears frame
def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()

# Sets up the log in frame
def setup_username(frame):
    clear_frame(frame)
    title = Label(frame, text = "Welcome to Kent's Workout Tracker!", padx=3, pady=3)
    title.grid(row = 0, column=0, columnspan=2)

    username_label = Label(frame, text = "Enter your name: ", padx=3, pady=3)
    username_label.grid(row=1, column=0)
    username_enter = Entry(frame, width=16)
    username_enter.grid(row=1, column=1, padx=3, pady=3)

    log_in_button = Button(frame, text="Log In", padx=3, pady=3)
    log_in_button.grid(row=2, column=0, columnspan=2)

    create_user_button = Button(frame, text="Create New User", padx=3, pady=3)
    create_user_button.grid(row=3, column=0, columnspan=2)

    error_label = Label(frame, text="")

    log_in_button.config(command=lambda: log_in(username_enter.get(), error_label, frame))
    create_user_button.config(command=lambda: setup_create_user(frame))

# Creates the main menu for the user to select what action they would like to take
def setup_main_menu(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text=f"Main Menu: {username}", padx=3, pady=3)
    title_label.grid(row=0, column=0, columnspan=2)

    workout_button = Button(frame, text="Workout", padx=3, pady=3, width=12)
    workout_button.grid(row=1, column=0)

    edit_routine_button = Button(frame, text="Edit Routine", padx=3, pady=3, width=12)
    edit_routine_button.grid(row=1, column=1)

    workout_history_button = Button(frame, text="History", padx=3, pady=3, width=12)
    workout_history_button.grid(row=2, column=0)

    settings_button = Button(frame, text="Settings", padx=3, pady=3, width=12)
    settings_button.grid(row=2, column=1)

    log_out_button = Button(frame, text="Log Out", padx=3, pady=3)
    log_out_button.grid(row=3, column=0, columnspan=2)

    workout_button.config(command=lambda: setup_routine_select(frame, username, setup_main_menu))
    edit_routine_button.config(command=lambda: setup_edit_routine_menu(frame, username))
    #workout_history_button.config(command=lambda: workout_history(frame))
    settings_button.config(command=lambda: setup_settings(frame, username))
    log_out_button.config(command=lambda: setup_username(frame))

# Create Routine Select menu
def setup_routine_select(frame, username, previous):
    clear_frame(frame)
    title_label = Label(frame, text="Workout", padx=3, pady=3, width=12)
    title_label.grid(row=0, column=0, columnspan=2)

    back_button = Button(frame, text="Back", padx=3, pady=3, width=12)
    back_button.grid(row=1, column=0)

    create_routine_button = Button(frame, text="Create Routine")

    routines = run_query("SELECT r.name FROM routines r JOIN users u ON r.users_id = u.users_id WHERE u.username = %s;", params=(username,))
    count = 2
    if routines:
        for routine in routines:
            routine_button = Button(frame, text=routine[0], padx=3, pady=3, width=12)
            routine_button.grid(row=count, column=0)
            count += 1
    else:
        no_routine_label = Label(frame, text="No Routine Found", padx=3, pady=3)
        no_routine_label.grid(row=2, column=0)
        create_routine_button.grid(row=3, column=0)

    back_button.config(command=lambda: previous(frame, username))
    create_routine_button.config(command=lambda: setup_name_routine(frame, username))

# Creates Routine Edit menu
def setup_edit_routine_menu(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text="Routine Editor", padx=3, pady=3)
    title_label.grid(row=0, column=0, columnspan=2)

    edit_routine_button = Button(frame, text="Edit Routine", padx=3, pady=3, width=12)
    edit_routine_button.grid(row=1, column=0)

    create_routine_button = Button(frame, text="Create Routine", padx=3, pady=3, width=12)
    create_routine_button.grid(row=1, column=1)

    back_button = Button(frame, text="Back", padx=3, pady=3, width=12)
    back_button.grid(row=2, column=0, columnspan=2)

    edit_routine_button.config(command=lambda: setup_routine_select(frame, username, setup_edit_routine_menu))
    create_routine_button.config(command=lambda: setup_name_routine(frame, username))
    back_button.config(command=lambda: setup_main_menu(frame, username))

# Creates Routine Namer frame
def setup_name_routine(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text="Routine Builder")
    title_label.grid(row=0, column=0, columnspan=2)

    routine_name_label = Label(frame, text="Routine Name: ", padx=3, pady=3)
    routine_name_label.grid(row=1, column=0)
    routine_name_entry = Entry(frame, width=16)
    routine_name_entry.grid(row=1, column=1, padx=3, pady=3)

    name_routine_button = Button(frame, text="Name", padx=3, pady=3, width=12)
    name_routine_button.grid(row=2, column=0, columnspan=2)

    back_button = Button(frame, text="Back", padx=3, pady=3, width=12)
    back_button.grid(row=3, column=0, columnspan=2)

    error_label = Label(frame, text="")

    name_routine_button.config(command=lambda: routine_available(frame, username, routine_name_entry.get(), error_label))
    back_button.config(command=lambda: setup_main_menu(frame, username))

# Create Routine Builder frame
def setup_routine_editor(frame, username, routine):
    clear_frame(frame)
    title_label = Label(frame, text=f"Routine Builder: {routine}", padx=3, pady=3)
    title_label.grid(row=0, column=0)

    back_button = Button(frame, text="Back", padx=3, pady=3)
    back_button.grid(row=1, column=0, columnspan=2)

    count = 2
    workouts = run_query("SELECT w.name FROM workouts w JOIN routines r ON w.routines_id = r.routines_id JOIN users u ON r.users_id = u.users_id WHERE u.username = %s AND r.name = %s;", (username, routine,))
    for workout in workouts:
        workout_label = Label(frame, text=workout[0], padx=3, pady=3)
        workout_label.grid(row=count, column=0)
        edit_workout_button = Button(frame, text="Edit Workout", padx=3, pady=3, width=12)
        edit_workout_button.grid(row=count, column=1)
        count += 1

    add_workout_button = Button(frame, text="Add Workout", padx=3, pady=3)
    add_workout_button.grid(row=count, column=0, columnspan=2)
    
    count += 1
    delete_routine_button = Button(frame, text="DELETE ROUTINE", bg="#FF0000", fg="#FFFFFF", padx=3, pady=3, width=12)
    delete_routine_button.grid(row=count, column=0, columnspan=2)

    back_button.config(command=lambda: setup_main_menu(frame, username))
    add_workout_button.config(command=lambda: setup_name_workout(frame, username, routine))
    delete_routine_button.config(command=lambda: setup_delete_routine(frame, username, routine))

# Creates Delete Routine frame
def setup_delete_routine(frame, username, routine):
    clear_frame(frame)
    are_you_sure_label = Label(frame, text=f"Are you sure you want to\ndelete your {routine} routine?")
    are_you_sure_label.grid(row=0, column=0)

    back_button = Button(frame, text="No, go back.", padx=3, pady=3, width=12)
    back_button.grid(row=1, column=0)

    delete_routine_button = Button(frame, text="Yes, delete routine.", bg="#FF0000", fg="#FFFFFF", padx=3, pady=3, width=12)
    delete_routine_button.grid(row=count, column=0, columnspan=2)

    back_button.config(command=lambda: setup_routine_editor(frame, username, routine))
    delete_routine_button.config(command=lambda: delete_routine(frame, username, routine))

# Creates Workout Namer frame
def setup_name_workout(frame, username, routine):
    clear_frame(frame)
    title_label = Label(frame, text="Workout Builder")
    title_label.grid(row=0, column=0, columnspan=2)

    workout_name_label = Label(frame, text="Workout Name: ", padx=3, pady=3)
    workout_name_label.grid(row=1, column=0)
    workout_name_entry = Entry(frame, width=16)
    workout_name_entry.grid(row=1, column=1, padx=3, pady=3)

    name_workout_button = Button(frame, text="Name", padx=3, pady=3, width=12)
    name_workout_button.grid(row=2, column=0, columnspan=2)

    back_button = Button(frame, text="Back", padx=3, pady=3, width=12)
    back_button.grid(row=3, column=0, columnspan=2)

    error_label = Label(frame, text="")

    name_workout_button.config(command=lambda: workout_available(frame, username, routine, workout_name_entry.get(), error_label))
    back_button.config(command=lambda: setup_routine_editor(frame, username, routine))

# Create Workout Builder frame
def setup_workout_editor(frame, username, routine, workout):
    clear_frame(frame)
    title_label = Label(frame, text=f"Workout Builder: {workout}", padx=3, pady=3)
    title_label.grid(row=0, column=0)

    save_button = Button(frame, text="Save", padx=3, pady=3)
    save_button.grid(row=1, column=0, columnspan=2)

    count = 2
    workouts = run_query("SELECT w.name FROM workouts w JOIN routines r ON w.routines_id = r.routines_id JOIN users u ON r.users_id = u.users_id WHERE u.username = %s AND r.name = %s;", (username, routine,))
    for workout in workouts:
        workout_label = Label(frame, text=workout[0], padx=3, pady=3)
        workout_label.grid(row=count, column=0)
        edit_workout_button = Button(frame, text="Edit Workout", padx=3, pady=3, width=12)
        edit_workout_button.grid(row=count, column=1)
        count += 1

    add_workout_button = Button(frame, text="Add Workout", padx=3, pady=3)
    add_workout_button.grid(row=count, column=0, columnspan=2)

    save_button.config(command=lambda: setup_routine_editor(frame, username, routine))
    add_workout_button.config(command=lambda: setup_name_workout(frame, username, routine))

# Creates the Change Username menu
def setup_change_username(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text=f"Change Username: {username}")
    title_label.grid(row=0, column=0)

    new_username_label = Label(frame, text="New Username: ", padx=3, pady=3)
    new_username_label.grid(row=1, column=0)
    new_username_entry = Entry(frame, width=16)
    new_username_entry.grid(row=1, column=1, padx=3, pady=3)

    confirm_new_username_button = Button(frame, text="Confirm New Username", padx=3, pady=3)
    confirm_new_username_button.grid(row=2, column=0, columnspan=2)

    back_button = Button(frame, text="Back", padx=3, pady=3, width=12)
    back_button.grid(row=3, column=0, columnspan=2)

    error_label = Label(frame, text="")

    confirm_new_username_button.config(command=lambda: new_username(frame, username, new_username_entry.get(), error_label))
    back_button.config(command=lambda: setup_settings(frame, username))

# Creates a user
def setup_create_user(frame):
    clear_frame(frame)
    title = Label(frame, text = "Create User", padx=3, pady=3)
    title.grid(row = 0, column=0, columnspan=2)

    username_label = Label(frame, text = "Enter your name: ", padx=3, pady=3)
    username_label.grid(row=1, column=0)
    username_enter = Entry(frame, width=30)
    username_enter.grid(row=1, column=1, padx=3, pady=3)

    gender_label = Label(frame, text = "What is your gender (m/f): ", padx=3, pady=3)
    gender_label.grid(row=2, column=0)
    gender_enter = Entry(frame, width=3)
    gender_enter.grid(row=2, column=1, padx=3, pady=3)

    create_user_button = Button(frame, text="Create User", padx=3, pady=3)
    create_user_button.grid(row=3, column=0, columnspan=2)

    return_button = Button(frame, text="Return to Log In", padx=3, pady=3)
    return_button.grid(row=4, column=0, columnspan=2)

    error_label = Label(frame, text="")

    create_user_button.config(command=lambda: create_new_user(frame, username_enter.get(), gender_enter.get(), error_label))
    return_button.config(command=lambda: setup_username(frame))

# Creates Settings menu
def setup_settings(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text=f"Settings: {username}", padx=3, pady=3)
    title_label.grid(row=0, column=0)

    back_button = Button(frame, text="Back", padx=3, pady=3, width=12)
    back_button.grid(row=1, column=0)

    change_name_button = Button(frame, text="Change Name", padx=3, pady=3, width=12)
    change_name_button.grid(row=2, column=0)

    delete_user_button = Button(frame, text="DELETE USER", bg="#FF0000", fg="#FFFFFF", padx=3, pady=3, width=12)
    delete_user_button.grid(row=3, column=0)

    back_button.config(command=lambda: setup_main_menu(frame, username))
    change_name_button.config(command=lambda: setup_change_username(frame, username))
    delete_user_button.config(command=lambda: setup_are_you_sure(frame, username))

# Confirms that the user really wants to delete their account
def setup_are_you_sure(frame, username):
    clear_frame(frame)
    are_you_sure_label = Label(frame, text=f"Are you sure you want to\ndelete your account and\nall of the data with it?\n\nIf so, type\n\"I, {username}, want to delete my account\"\ninto the textbox below.", padx=3, pady=3)
    are_you_sure_label.grid(row=0, column=0)

    delete_text_enter = Entry(frame, width=27)
    delete_text_enter.grid(row=1, column=0, padx=3, pady=3)

    delete_user_button = Button(frame, text="DELETE USER", bg="#FF0000", fg="#FFFFFF", padx=3, pady=3, width=12)
    delete_user_button.grid(row=2, column=0)

    back_button = Button(frame, text="Back", padx=3, pady=3, width=12)
    back_button.grid(row=3, column=0)

    error_label = Label(frame, text="")

    back_button.config(command=lambda: setup_settings(frame, username))
    delete_user_button.config(command=lambda: delete_user(frame, username, delete_text_enter.get(), error_label))


''' MySQL Query Functions '''
# Run SQL query
def run_query(query, params=None, commit=False):
    cursor, connect = get_db_connection()
    try:
        cursor.execute(query, params)
        if commit:
            connect.commit()
            return
        else:
            results = cursor.fetchall()
            return results
    finally:
        cursor.close()
        connect.close()

# Logs into the main menu if the username is valid
def log_in(username, error_label, frame):
    if run_query("SELECT users_id FROM users WHERE username = %s LIMIT 1", (username,)):
        setup_main_menu(frame, username)
    else:
        error_label.config(text="Invalid Name: Try again.")
        error_label.grid(row=4, column=0, columnspan=2)

# Creates a new user if the user is valid
def create_new_user(frame, username, gender, error_label):
    gender = gender.lower()
    if run_query("SELECT users_id FROM users WHERE username = %s LIMIT 1", (username,)):
        error_label.config(text="Name Unavailable: Enter a different name.")
        error_label.grid(row=5, column=0, columnspan=2)
    elif gender != "m" and gender != "f":
        error_label.config(text="Gender Entered Incorrectly: Please type m or f in the gender entry box.")
        error_label.grid(row=5, column=0, columnspan=2)
    else:
        if gender == "m":
            gender = "Male"
        elif gender == "f":
            gender = "Female"
        run_query("INSERT INTO users (username, sex) VALUES (%s, %s);", (username, gender,), commit=True)
        setup_main_menu(frame, username)

# Changes username if the name isn't already taken
def new_username(frame, old_username, new_username, error_label):
    if run_query("SELECT users_id FROM users WHERE username = %s LIMIT 1", (new_username,)):
        error_label.config(text="Username Not Avaliable: Enter a different name.")
        error_label.grid(row=4, column=0, columnspan=2)
        return
    else: 
        clear_frame(frame)
        run_query("UPDATE users SET username = %s WHERE username = %s;", params=(new_username, old_username,), commit=True)
        setup_main_menu(frame, new_username)
        return

# Deletes a users account
def delete_user(frame, username, text, error_label):
    if text == f"I, {username}, want to delete my account":
        clear_frame(frame)

        # Delete exercise history
        run_query("DELETE eh " \
        "FROM exercises_history eh " \
        "JOIN users u " \
        "ON eh.users_id = u.users_id " \
        "WHERE username = %s;", params=(username,), commit=True)

        # Delete exercises in workouts
        run_query("DELETE eiw " \
        "FROM exercises_in_workout eiw " \
        "JOIN workouts w " \
        "ON eiw.workouts_id = w.workouts_id " \
        "JOIN routines r " \
        "ON w.routines_id = r.routines_id " \
        "JOIN users u " \
        "ON r.users_id = u.users_id " \
        "WHERE username = %s;", params=(username,), commit=True)

        # Delete workouts
        run_query("DELETE w " \
        "FROM workouts w " \
        "JOIN routines r " \
        "ON w.routines_id = r.routines_id " \
        "JOIN users u " \
        "ON r.users_id = u.users_id " \
        "WHERE username = %s;", params=(username,), commit=True)

        # Delete routines
        run_query("DELETE r " \
        "FROM routines r " \
        "JOIN users u " \
        "ON r.users_id = u.users_id " \
        "WHERE username = %s;", params=(username,), commit=True)
        
        # Delete user
        run_query("DELETE users " \
        "FROM users " \
        "WHERE username = %s;", params=(username,), commit=True)

        setup_username(frame)
    else:
        error_label.config(text="That was the wrong text.\nIf you would like to keep your account,\nclick the back button.", padx=3, pady=3)
        error_label.grid(row=4, column=0)

# Creates a Routine if the routine name is available
def routine_available(frame, username, routine_name, error_label):
    if run_query("SELECT routines_id FROM routines r JOIN users u ON r.users_id = u.users_id WHERE r.name = %s AND u.username = %s;", (routine_name, username)):
        error_label.config(text="Routine Name Unavailable: Enter a different routine name.")
        error_label.grid(row=4, column=0, columnspan=2)
    else:
        clear_frame(frame)
        user_id = run_query("SELECT users_id FROM users WHERE username = %s", (username,))
        run_query("INSERT INTO routines (users_id, name) VALUES (%s, %s)", (user_id[0][0], routine_name,), commit=True)
        setup_routine_editor(frame, username, routine_name)

# Creates a Workout in a routine
def workout_available(frame, username, routine_name, workout_name, error_label):
    if run_query("SELECT w.name FROM workouts w JOIN routines r ON w.routines_id = r.routines_id JOIN users u ON r.users_id = u.users_id WHERE u.username = %s AND r.name = %s AND w.name = %s;", (username, routine_name, workout_name,)):
        error_label.config(text="Workout Name Unavailable: Enter a different workout name.")
        error_label.grid(row=4, column=0, columnspan=2)
    else:
        clear_frame(frame)
        setup_workout_editor(frame, username, routine_name, workout_name)

# Deletes a routine
def delete_routine(frame, username, routine):
    clear_frame(frame)

    # Delete exercises in workouts
    run_query("DELETE eiw " \
    "FROM exercises_in_workout eiw " \
    "JOIN workouts w " \
    "ON eiw.workouts_id = w.workouts_id " \
    "JOIN routines r " \
    "ON w.routines_id = r.routines_id " \
    "JOIN users u " \
    "ON r.users_id = u.users_id " \
    "WHERE u.username = %s AND r.name = %s;", params=(username, routine,), commit=True)

    # Delete workouts
    run_query("DELETE w " \
    "FROM workouts w " \
    "JOIN routines r " \
    "ON w.routines_id = r.routines_id " \
    "JOIN users u " \
    "ON r.users_id = u.users_id " \
    "WHERE u.username = %s AND r.name = %s;", params=(username, routine,), commit=True)

    # Delete routines
    run_query("DELETE r " \
    "FROM routines r " \
    "JOIN users u " \
    "ON r.users_id = u.users_id " \
    "WHERE u.username = %s AND r.name = %s;", params=(username, routine,), commit=True)

    setup_main_menu(frame, username)
    

# Start the program
if __name__ == "__main__":
    main()