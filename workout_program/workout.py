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


''' FRAME SETUP FUNCTIONS '''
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

    log_in_button = Button(frame, text="Log In", pady=3)
    log_in_button.grid(row=2, column=0, columnspan=2)

    create_user_button = Button(frame, text="Create New User", pady=3)
    create_user_button.grid(row=3, column=0, columnspan=2)

    error_label = Label(frame, text="")

    log_in_button.config(command=lambda: log_in(username_enter.get(), error_label, frame))
    create_user_button.config(command=lambda: setup_create_user(frame))

# Creates the main menu for the user to select what action they would like to take
def setup_main_menu(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text=f"Main Menu: {username}", padx=3, pady=3)
    title_label.grid(row=0, column=0, columnspan=2)

    routine_button = Button(frame, text="Select Workout Routine", pady=3, width=25, bg="#0000FF", fg="#FFFFFF", command=lambda: setup_routine_select(frame, username))
    routine_button.grid(row=1, column=0, columnspan=2)

    workout_history_button = Button(frame, text="History", pady=3, width=12)
    workout_history_button.grid(row=2, column=0)

    settings_button = Button(frame, text="Settings", pady=3, width=12, command=lambda: setup_settings(frame, username))
    settings_button.grid(row=2, column=1)

    log_out_button = Button(frame, text="Log Out", pady=3, command=lambda: setup_username(frame))
    log_out_button.grid(row=3, column=0, columnspan=2)

    #workout_history_button.config(command=lambda: workout_history(frame))

# Create Routine Select menu
def setup_routine_select(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text="Select Routine", padx=3, pady=3)
    title_label.grid(row=0, column=0)

    back_button = Button(frame, text="Back", pady=3, width=12, command=lambda: setup_main_menu(frame, username))
    back_button.grid(row=1, column=0)

    create_routine_button = Button(frame, text="Create Routine", command=lambda: setup_name_routine(frame, username))

    routines = run_query("SELECT r.name FROM routines r JOIN users u ON r.users_id = u.users_id WHERE u.username = %s;", params=(username,))
    count = 2
    if routines:
        for routine in routines:
            routine_label = Label(frame, text=routine[0], padx=3, pady=3)
            routine_label.grid(row=count, column=0)
            routine_button = Button(frame, text="Select", command=lambda routine_name=routine[0]: setup_workout_select(frame, username, routine_name), pady=3, width=12)
            routine_button.grid(row=count, column=1)            
            routine_button = Button(frame, text="Edit", command=lambda routine_name=routine[0]: setup_routine_editor(frame, username, routine_name), pady=3, width=12)
            routine_button.grid(row=count, column=2)
            count += 1
        create_routine_button.grid(row=count, column=0, columnspan=3)
    else:
        no_routine_label = Label(frame, text="No Routine Found", padx=3, pady=3)
        no_routine_label.grid(row=2, column=0)
        create_routine_button.grid(row=3, column=0)

# Creates Workout Selector out of routine frame
def setup_workout_select(frame, username, routine):
    clear_frame(frame)
    title_label = Label(frame, text=f"Workout Select: {routine}", padx=3, pady=3)
    title_label.grid(row=0, column=0)

    back_button = Button(frame, text="Back", pady=3, width=12, command=lambda: setup_main_menu(frame, username))
    back_button.grid(row=1, column=0)

    no_workouts_label = Label(frame, text="No Workouts", padx=3, pady=3)

    count = 2
    workouts = run_query("SELECT w.name FROM workouts w JOIN routines r ON w.routines_id = r.routines_id JOIN users u ON r.users_id = u.users_id WHERE u.username = %s AND r.name = %s;", (username, routine,))
    if workouts:
        for workout in workouts:
            workout_label = Label(frame, text=workout[0], padx=3, pady=3)
            workout_label.grid(row=count, column=0)
            select_workout_button = Button(frame, text="Select",pady=3, width=12, command=lambda workout_name=workout[0] : setup_workout(frame, username, routine, workout_name))
            select_workout_button.grid(row=count, column=1)
            edit_workout_button = Button(frame, text="Edit Workout", pady=3, width=12, command=lambda workout_name=workout[0] : setup_workout_editor(frame, username, routine, workout_name))
            edit_workout_button.grid(row=count, column=2)
            count += 1
    else:
        no_workouts_label.grid(row=count, column=0)
        count += 1

    add_workout_button = Button(frame, text="Add Workout", pady=3)
    add_workout_button.grid(row=count, column=0, columnspan=2)

    add_workout_button.config(command=lambda: setup_name_workout(frame, username, routine))

# Creates the Workout frame
def setup_workout(frame, username, routine, workout):
    clear_frame(frame)
    title_label = Label(frame, text="")

# Creates Routine Namer frame
def setup_name_routine(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text="Routine Builder")
    title_label.grid(row=0, column=0, columnspan=2)

    routine_name_label = Label(frame, text="Routine Name: ", padx=3, pady=3)
    routine_name_label.grid(row=1, column=0)
    routine_name_entry = Entry(frame, width=16)
    routine_name_entry.grid(row=1, column=1, padx=3, pady=3)

    name_routine_button = Button(frame, text="Name", pady=3, width=12)
    name_routine_button.grid(row=2, column=0, columnspan=2)

    back_button = Button(frame, text="Back", pady=3, width=12)
    back_button.grid(row=3, column=0, columnspan=2)

    error_label = Label(frame, text="")

    name_routine_button.config(command=lambda: routine_available(frame, username, routine_name_entry.get(), error_label))
    back_button.config(command=lambda: setup_main_menu(frame, username))

# Create Routine Builder frame
def setup_routine_editor(frame, username, routine):
    clear_frame(frame)
    title_label = Label(frame, text=f"Routine Builder: {routine}", padx=3, pady=3)
    title_label.grid(row=0, column=0)

    back_button = Button(frame, text="Back", pady=3, width=14, command=lambda: setup_routine_select(frame, username))
    back_button.grid(row=1, column=0)

    rename_button = Button(frame, text="Rename Routine", pady=3, width=14, command=lambda: setup_rename_routine(frame, username, routine))
    rename_button.grid(row=2, column=0)
    
    delete_routine_button = Button(frame, text="DELETE ROUTINE", bg="#FF0000", fg="#FFFFFF", pady=3, width=14, command=lambda: setup_delete_routine(frame, username, routine))
    delete_routine_button.grid(row=3, column=0)

# Creates Delete Routine frame
def setup_delete_routine(frame, username, routine):
    clear_frame(frame)
    are_you_sure_label = Label(frame, text=f"Are you sure you want to\ndelete your {routine} routine?")
    are_you_sure_label.grid(row=0, column=0)

    back_button = Button(frame, text="No, go back.", pady=3, width=12)
    back_button.grid(row=1, column=0)

    delete_routine_button = Button(frame, text="Yes, delete routine.", bg="#FF0000", fg="#FFFFFF", pady=3, width=12)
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

    error_label = Label(frame, text="")

    name_workout_button = Button(frame, text="Name", pady=3, width=12, command=lambda: workout_available(frame, username, routine, workout_name_entry.get(), error_label))
    name_workout_button.grid(row=2, column=0, columnspan=2)

    back_button = Button(frame, text="Back", pady=3, width=12, command=lambda: setup_routine_editor(frame, username, routine))
    back_button.grid(row=3, column=0, columnspan=2)

# Create Workout Builder frame
def setup_workout_editor(frame, username, routine, workout):
    clear_frame(frame)
    title_label = Label(frame, text=f"Workout Editor: {workout}", padx=3, pady=3)
    title_label.grid(row=0, column=0)

    back_button = Button(frame, text="Back", pady=3, width=12, command=lambda: setup_workout_select(frame, username, routine))
    back_button.grid(row=1, column=0)

    no_exercises_label = Label(frame, text="No Exercises")

    count = 2
    exercises = run_query("SELECT e.name, eiw.sets, eiw.reps_lower, eiw.reps_upper, eiw.rir, eiw.`order` " \
    "FROM exercises e " \
    "JOIN exercises_in_workout eiw " \
    "ON e.exercises_id = eiw.exercises_id " \
    "JOIN workouts w  " \
    "ON eiw.workouts_id = w.workouts_id " \
    "JOIN routines r " \
    "ON w.routines_id = r.routines_id " \
    "JOIN users u " \
    "ON r.users_id = u.users_id " \
    "WHERE u.username = %s AND r.name = %s AND  w.name = %s " \
    "ORDER BY `order` ASC;", params=(username, routine, workout,))
    if exercises:
        for exercise in exercises:
            exercise_label = Label(frame, text=f"{exercise[5]}. {exercise[0].upper()}:\nSets - {exercise[1]}\nReps - {exercise[2]}-{exercise[3]}\nRIR: {exercise[4]}", padx=3, pady=3)
            exercise_label.grid(row=count, column=0)
            edit_button = Button(frame, text="Edit", pady=3, width=12, command=lambda exercise_name=exercise[0]: setup_edit_exercise(frame, username, routine, workout, exercise_name))
            edit_button.grid(row=count, column=1)
            count += 1
    else:
        no_exercises_label.grid(row=count, column=0)
        count += 1

    add_exercise_button = Button(frame, text="Add Exercise", pady=3, width=12, command=lambda: setup_exercise_select(frame, username, routine, workout))
    add_exercise_button.grid(row=count, column=0)

# Creates exercise select frame
def setup_exercise_select(frame, username, routine, workout):
    clear_frame(frame)
    title_label = Label(frame, text="Exercise Select:", padx=3, pady=3)
    title_label.grid(row=0, column=0)

    back_button = Button(frame, text="Back", pady=3, width=12, command=lambda: setup_workout_editor(frame, username, routine))
    back_button.grid(row=1, column=0)

    exercises = run_query("SELECT name FROM exercises;")
    row = 2
    column = 0
    if exercises:
        for exercise in exercises:
            exercise_button = Button(frame, text=exercise[0], pady=3, command=lambda exercise=exercise[0]: setup_edit_exercise(frame, username, routine, workout, exercise))
            exercise_button.grid(row=row, column=column)
            column += 1
            if column == 11:
                column = 0
                row += 1

    new_exercise_button = Button(frame, text="New Exercise", pady=3, command=lambda: setup_new_exercise(frame, username, routine, workout))
    new_exercise_button.grid(row=row, column=column)

# Creates Exercise Edit frame
def setup_edit_exercise(frame, username, routine, workout, exercise):
    clear_frame(frame)
    title_label = Label(frame, text=f"Exercise Editor: {exercise}", padx=3, pady=3)
    title_label.grid(row=0, column=0)

    exercise_info = run_query("SELECT e.name, eiw.sets, eiw.reps_lower, eiw.reps_upper, eiw.rir, eiw.`order` " \
    "FROM exercises e " \
    "RIGHT JOIN exercises_in_workout eiw " \
    "ON e.exercises_id = eiw.exercises_id " \
    "JOIN workouts w  " \
    "ON eiw.workouts_id = w.workouts_id " \
    "JOIN routines r " \
    "ON w.routines_id = r.routines_id " \
    "JOIN users u " \
    "ON r.users_id = u.users_id " \
    "WHERE u.username = %s AND r.name = %s AND  w.name = %s AND e.name = %s " \
    "ORDER BY `order` ASC;", params=(username, routine, workout, exercise,))

    sets_label = Label(frame, text="Sets: ")
    sets_label.grid(row=1, column=0)
    sets_entry = Entry(frame)
    sets_entry.grid(row=1, column=1)
    if exercise_info[0][1]:
        sets_entry.insert(0, exercise_info[0][1])

    reps_lower_label = Label(frame, text="Reps (lower): ")
    reps_lower_label.grid(row=2, column=0)
    reps_lower_entry = Entry(frame)
    reps_lower_entry.grid(row=2, column=1)
    if exercise_info[0][2]:
        reps_lower_entry.insert(0, exercise_info[0][2])

    reps_upper_label = Label(frame, text="Reps (upper): ")
    reps_upper_label.grid(row=3, column=0)
    reps_upper_entry = Entry(frame)
    reps_upper_entry.grid(row=3, column=1)
    if exercise_info[0][3]:
        reps_upper_entry.insert(0, exercise_info[0][3])

    rir_label = Label(frame, text="RIR: ")
    rir_label.grid(row=4, column=0)
    rir_entry = Entry(frame)
    rir_entry.grid(row=4, column=1)
    if exercise_info[0][4]:
        rir_entry.insert(0, exercise_info[0][4])

    order = 1
    if exercise_info[0][5]:
        order = exercise_info[0][5]
    else:
        order = run_query("SELECT eiw.`order` " \
        "FROM exercises_in_workout eiw " \
        "JOIN workouts w " \
        "ON eiw.workouts_id = w.workouts_id " \
        "JOIN routines r " \
        "ON w.routines_id = r.routines_id " \
        "JOIN users u " \
        "ON r.users_id = u.users_id " \
        "WHERE u.username = %s AND r.name = %s AND w.name =  %s " \
        "ORDER BY eiw.`order` DESC " \
        "LIMIT 1;", params=(username, routine, workout))
        order = order[0][0] if order else None
        if order:
            order += 1
        else:
            order = 1
    order_label = Label(frame, text=f"Order: {order}")
    order_label.grid(row=5, column=0, columnspan=2)

    save_button = Button(frame, text="Save", command=lambda: save_exercise(username, routine, workout, exercise, sets_entry.get(), reps_lower_entry.get(), reps_upper_entry.get(), rir_entry.get(), order))
    save_button.grid(row=6, column=0, columnspan=2)


# Create New Exercise entry frame
def setup_new_exercise(frame, username, routine, workout):
    clear_frame(frame)
    title_label = Label(frame, text="New Exercise: ")
    title_label.grid(row=0, column=0, columnspan=2)

    exercise_name_label = Label(frame, text="Exercise Name: ", padx=3, pady=3)
    exercise_name_label.grid(row=1, column=0)
    exercise_name_entry = Entry(frame, width=16)
    exercise_name_entry.grid(row=1, column=1, padx=3, pady=3)

    error_label = Label(frame, text="")
    
    name_workout_button = Button(frame, text="Name", pady=3, width=12, command=lambda: exercise_available(frame, username, routine, workout, exercise_name_entry.get(), error_label))
    name_workout_button.grid(row=2, column=0, columnspan=2)

    back_button = Button(frame, text="Back", pady=3, width=12, command=lambda:setup_exercise_select(frame, username, routine, workout))
    back_button.grid(row=3, column=0, columnspan=2)

# Creates the Change Username menu
def setup_change_username(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text=f"Change Username: {username}")
    title_label.grid(row=0, column=0)

    new_username_label = Label(frame, text="New Username: ", padx=3, pady=3)
    new_username_label.grid(row=1, column=0)
    new_username_entry = Entry(frame, width=16)
    new_username_entry.grid(row=1, column=1, padx=3, pady=3)

    confirm_new_username_button = Button(frame, text="Confirm New Username", pady=3)
    confirm_new_username_button.grid(row=2, column=0, columnspan=2)

    back_button = Button(frame, text="Back", pady=3, width=12)
    back_button.grid(row=3, column=0, columnspan=2)

    error_label = Label(frame, text="")

    confirm_new_username_button.config(command=lambda: new_username(frame, username, new_username_entry.get(), error_label))
    back_button.config(command=lambda: setup_settings(frame, username))

# Creates User Creation frame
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

    create_user_button = Button(frame, text="Create User", pady=3)
    create_user_button.grid(row=3, column=0, columnspan=2)

    return_button = Button(frame, text="Return to Log In", pady=3)
    return_button.grid(row=4, column=0, columnspan=2)

    error_label = Label(frame, text="")

    create_user_button.config(command=lambda: create_new_user(frame, username_enter.get(), gender_enter.get(), error_label))
    return_button.config(command=lambda: setup_username(frame))

# Creates Settings menu frame
def setup_settings(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text=f"Settings: {username}", padx=3, pady=3)
    title_label.grid(row=0, column=0)

    back_button = Button(frame, text="Back", pady=3, width=12)
    back_button.grid(row=1, column=0)

    change_name_button = Button(frame, text="Change Name", pady=3, width=12)
    change_name_button.grid(row=2, column=0)

    delete_user_button = Button(frame, text="DELETE USER", bg="#FF0000", fg="#FFFFFF", pady=3, width=12)
    delete_user_button.grid(row=3, column=0)

    back_button.config(command=lambda: setup_main_menu(frame, username))
    change_name_button.config(command=lambda: setup_change_username(frame, username))
    delete_user_button.config(command=lambda: setup_are_you_sure(frame, username))

# Create a frame to confirm that the user really wants to delete their account
def setup_are_you_sure(frame, username):
    clear_frame(frame)
    are_you_sure_label = Label(frame, text=f"Are you sure you want to\ndelete your account and\nall of the data with it?\n\nIf so, type\n\"I, {username}, want to delete my account\"\ninto the textbox below.", padx=3, pady=3)
    are_you_sure_label.grid(row=0, column=0)

    delete_text_enter = Entry(frame, width=27)
    delete_text_enter.grid(row=1, column=0, padx=3, pady=3)

    delete_user_button = Button(frame, text="DELETE USER", bg="#FF0000", fg="#FFFFFF", pady=3, width=12)
    delete_user_button.grid(row=2, column=0)

    back_button = Button(frame, text="Back", pady=3, width=12)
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

# Inserts a new user if the user is valid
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

# Updates username if the name isn't already taken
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

# Inserts a Routine if the routine name is available
def routine_available(frame, username, routine_name, error_label):
    if run_query("SELECT routines_id FROM routines r JOIN users u ON r.users_id = u.users_id WHERE r.name = %s AND u.username = %s;", (routine_name, username)):
        error_label.config(text="Routine Name Unavailable: Enter a different routine name.")
        error_label.grid(row=4, column=0, columnspan=2)
    else:
        clear_frame(frame)
        user_id = run_query("SELECT users_id FROM users WHERE username = %s", (username,))
        run_query("INSERT INTO routines (users_id, name) VALUES (%s, %s)", params=(user_id[0][0], routine_name,), commit=True)
        setup_workout_select(frame, username, routine_name)

# Inserts a Workout in a routine
def workout_available(frame, username, routine, workout_name, error_label):
    if run_query("SELECT w.name FROM workouts w JOIN routines r ON w.routines_id = r.routines_id JOIN users u ON r.users_id = u.users_id WHERE u.username = %s AND r.name = %s AND w.name = %s;", (username, routine, workout_name,)):
        error_label.config(text="Workout Name Unavailable: Enter a different workout name.")
        error_label.grid(row=4, column=0, columnspan=2)
    else:
        clear_frame(frame)
        routine_id = run_query("SELECT routines_id FROM routines WHERE name = %s", (routine,))
        run_query("INSERT INTO workouts (routines_id, name) VALUES (%s, %s)", params=(routine_id[0][0], workout_name,), commit=True)
        setup_workout_editor(frame, username, routine, workout_name)

# Inserts a Exercise if available
def exercise_available(frame, username, routine, workout, exercise_name, error_label):
    if run_query("SELECT name FROM exercises WHERE name = %s;", params=(exercise_name,)):
        setup_edit_exercise(frame, username, routine, workout, exercise_name)
    else: 
        run_query("INSERT INTO exercises (name) VALUES (%s);", params=(exercise_name,), commit=True)
        setup_edit_exercise(frame, username, routine, workout, exercise_name)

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

# Updates Exercise in Workout
def save_exercise(username, routine, workout, exercise, sets, reps_lower, reps_upper, rir, order, error_label):
    if sets != int:
        error_label.config(text="Wrong Input Type: Enter an integer for SETS.")
    if reps_lower != int:
        error_label.config(text="Wrong Input Type: Enter an integer for LOWER REPS.")
    if reps_upper != int:
        error_label.config(text="Wrong Input Type: Enter an integer for UPPER REPS.")
    if rir != int:
        error_label.config(text="Wrong Input Type: Enter an integer for RIR.")

    else:   
        run_query("UPDATE exercises_in_workout eiw " \
        "JOIN exercises e " \
        "ON e.exercises_id = eiw.exercises_id " \
        "JOIN workouts w " \
        "ON eiw.workouts_id = w.workouts_id " \
        "JOIN routines r " \
        "ON w.routines_id = r.routines_id " \
        "JOIN users u " \
        "ON r.users_id = u.users_id "
        "SET eiw.sets = %s, eiw.reps_lower = %s, eiw.reps_upper = %s, eiw.rir = %s, eiw.`order` = %s "
        "WHERE u.username = %s AND r.name = %s AND w.name = %s AND e.name = %s;", params=(sets, reps_lower, reps_upper, rir, order, username, routine, workout, exercise,), commit=True)

    

# Start the program
if __name__ == "__main__":
    main()