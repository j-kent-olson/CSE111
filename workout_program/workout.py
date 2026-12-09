import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import tkinter as tk
from tkinter import Frame, Label, Button, Entry
from datetime import datetime 

def main():
    root = tk.Tk()
    frame_main = Frame(root)
    root.option_add("*Font", "Helvetica 16")
    frame_main.master.title("Workout")
    frame_main.pack(padx=3, pady=3, fill = tk.BOTH, expand=True)
    setup_username(frame_main)
    frame_main.mainloop()

# Sets up the log in frame
def setup_username(frame):
    clear_frame(frame)
    title = Label(frame, text = "Welcome to Kent's Workout Tracker!")
    title.grid(row = 0, column=0, columnspan=2, padx=3, pady=3)

    username_label = Label(frame, text = "Enter your name: ")
    username_label.grid(row=1, column=0, padx=3, pady=3)
    username_enter = Entry(frame, width=16)
    username_enter.grid(row=1, column=1, padx=3, pady=3)

    log_in_button = Button(frame, text="Log In")
    log_in_button.grid(row=2, column=0, columnspan=2, padx=3, pady=3)

    create_user_button = Button(frame, text="Create New User")
    create_user_button.grid(row=3, column=0, columnspan=2, padx=3, pady=3)

    error_label = Label(frame, text="")

    log_in_button.config(command=lambda: log_in(username_enter.get(), error_label, frame))
    create_user_button.config(command=lambda: setup_create_user(frame))

# Logs into the main menu if the username is valid
def log_in(username, error_label, frame):
    if run_query("SELECT users_id FROM users WHERE username = %s LIMIT 1", (username,)):
        setup_main_menu(frame, username)
    else:
        error_label.config(text="Invalid Name: Try again.")
        error_label.grid(row=4, column=0, columnspan=2)


# Creates a user
def setup_create_user(frame):
    clear_frame(frame)
    title = Label(frame, text = "Create User")
    title.grid(row = 0, column=0, columnspan=2, padx=3, pady=3)

    username_label = Label(frame, text = "Enter your name: ")
    username_label.grid(row=1, column=0, padx=3, pady=3)
    username_enter = Entry(frame, width=30)
    username_enter.grid(row=1, column=1, padx=3, pady=3)

    gender_label = Label(frame, text = "What is your gender (m/f): ")
    gender_label.grid(row=2, column=0, padx=3, pady=3)
    gender_enter = Entry(frame, width=3)
    gender_enter.grid(row=2, column=1, padx=3, pady=3)

    create_user_button = Button(frame, text="Create User")
    create_user_button.grid(row=3, column=0, columnspan=2, padx=3, pady=3)

    return_button = Button(frame, text="Return to Log In")
    return_button.grid(row=4, column=0, columnspan=2, padx=3, pady=3)

    error_label = Label(frame, text="")

    create_user_button.config(command=lambda: create_new_user(frame, username_enter.get(), gender_enter.get(), error_label))
    return_button.config(command=lambda: setup_username(frame))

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
        run_query("INSERT INTO users (username, sex) VALUES (%s, %s);", (username, gender,))
        setup_main_menu(frame, username)

# Creates the main menu for the user to select what action they would like to take
def setup_main_menu(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text=f"Main Menu: {username}")
    title_label.grid(row=0, column=0, columnspan=2, padx=3, pady=3)

    workout_button = Button(frame, text="Workout", padx=3, pady=3, width=12)
    workout_button.grid(row=1, column=0)

    create_routine_button = Button(frame, text="Create Routine", padx=3, pady=3, width=12)
    create_routine_button.grid(row=1, column=1)

    workout_history_button = Button(frame, text="History", padx=3, pady=3, width=12)
    workout_history_button.grid(row=2, column=0)

    settings_button = Button(frame, text="Settings", padx=3, pady=3, width=12)
    settings_button.grid(row=2, column=1)

    log_out_button = Button(frame, text="Log Out", padx=3, pady=3)
    log_out_button.grid(row=3, column=0, columnspan=2)

    workout_button.config(command=lambda: setup_workout_menu(frame, username))
    create_routine_button.config(command=lambda: create_routine(frame))
    workout_history_button.config(command=lambda: workout_history(frame))
    settings_button.config(command=lambda: setup_settings(frame, username))
    log_out_button.config(command=lambda: setup_username(frame))

# Gets users workout routine
def setup_workout_menu(username):
    return

# Creates workout routine
def create_workout():
    return

# Creates settings menu
def setup_settings(frame, username):
    clear_frame(frame)
    title_label = Label(frame, text=f"Settings: {username}")
    title_label.grid(row=0, column=0)

    back_button = Button(frame, text="Back", padx=3, pady=3, width=12)
    back_button.grid(row=1, column=0)

    delete_user_button = Button(frame, text="DELETE USER", bg="#FF0000", fg="#FFFFFF", padx=3, pady=3, width=12)
    delete_user_button.grid(row=2, column=0)

    back_button.config(command=lambda: setup_main_menu(frame, username))
    delete_user_button.config(command=lambda: are_you_sure(frame, username))

# Validates that the user really wants to delete their account
def are_you_sure(frame, username):
    clear_frame(frame)
    are_you_sure_label = Label(frame, text=f"Are you sure you want to\ndelete your account and\nall of the data with it?\n\nIf so, type\n\"I, {username}, want to delete my account\"\ninto the textbox below.", padx=3, pady=3)
    are_you_sure_label.grid(row=0, column=0)

    delete_text_enter = Entry(frame, width=25)
    delete_text_enter.grid(row=1, column=0, padx=3, pady=3)

    delete_user_button = Button(frame, text="DELETE USER", bg="#FF0000", fg="#FFFFFF", padx=3, pady=3, width=12)
    delete_user_button.grid(row=2, column=0)

    back_button = Button(frame, text="Back", padx=3, pady=3, width=12)
    back_button.grid(row=3, column=0)

    error_label = Label(frame, text="")

    back_button.config(command=lambda: setup_settings(frame, username))
    delete_user_button.config(command=lambda: delete_user(frame, username, delete_text_enter.get(), error_label))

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


# Populates workout database

# Clears frame
def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()

# Creates a connection object to the database
def get_db_connection():
    load_dotenv()
    connect = mysql.connector.connect(user=os.getenv("DB_USER"),
                                database=os.getenv("DB_NAME"),
                                password=os.getenv("DB_PASSWORD"),
                                host=os.getenv("DB_HOST"))
    cursor = connect.cursor()
    return cursor, connect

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

if __name__ == "__main__":
    main()