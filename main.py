import os
from datetime import datetime

print("================================")
print("          STUDYMIRROR")
print("     Daily Performance Tracker")
print("================================")
def get_planned_tasks():
    while True:
        try:
            planned_tasks =int(input("Planned tasks: "))
            if planned_tasks <= 0:
                print("Please enter a value greater than 0.")
            else:
                return planned_tasks
        except ValueError:
            print("Please enter a valid number.")

def get_completed_tasks(planned_tasks):
    while True:
        try:
            completed_tasks = int(input("Completed tasks: "))
            if completed_tasks<0 or completed_tasks>planned_tasks:
                print(f"Please enter a value between 0 and {planned_tasks}")   
            else:
                return completed_tasks
        except ValueError:
            print("Please enter a valid number.")

def get_study_hours():
    while True:
        try:
            study_hours = float(input("Study hours: "))
            if study_hours < 0:
                print("Study hours cannot be negative.")
            else:
                return study_hours
        except ValueError:
            print("Please enter a valid number.") 

def get_focus_score():
    focus_options = {
        1: ("High", 100),
        2: ("Good", 75),
        3: ("Moderate", 50),
        4: ("Low", 0)
    }

    while True:
        print("\nSelect Focus Level")
        print("1. High")
        print("2. Good")
        print("3. Moderate")
        print("4. Low")

        try:
            choice = int(input("Choose an option: "))

            if choice in focus_options:
                return focus_options[choice] [1]
            else:
                print("Invalid selection. Choose an option from 1 to 4.")

        except ValueError:
            print("Please enter a valid number.")

def calculate_final_score(completed_tasks,planned_tasks,study_hours,focus_score):
    print("\nPerformance Analysis")
    completion_percentage = (completed_tasks/planned_tasks)*100
    print(f"Task Completion: {completion_percentage:.2f}%")
    if study_hours >= 6:
        study_hours_score = 100
    else:
        study_hours_score = (study_hours/6)*100
    print(f"Study Time Score: {study_hours_score:.2f}%")
    final_score = (completion_percentage*0.4 + study_hours_score*0.3 + focus_score*0.3)
    return final_score, completion_percentage, study_hours_score

def generate_final_report(final_score):
    print("\nDaily Performance Report")
    print(f"Overall Score: {final_score:.2f}%")
    if final_score >= 90:
        print("Excellent")
        print("Outstanding work! Keep it up.")
    elif final_score >=75:
        print("Good")
        print("Great progress! Stay consistent.")
    elif final_score >=55:
        print("Average")
        print("Good effort! Keep improving.")
    elif final_score >=40:
        print("Needs Improvement")
        print("Focus on your daily goals.")
    else:
        print("Poor")
        print("Start small and build consistency.")

def generate_smart_feedback(completion_percentage, study_hours_score, focus_score):

    print("\nSmart Performance Feedback")

    weak_areas = []

    if completion_percentage < 75:
        weak_areas.append("Task Completion")

    if study_hours_score < 75:
        weak_areas.append("Study Time")

    if focus_score < 75:
        weak_areas.append("Focus Level")
    print("\n========== SMART FEEDBACK ==========")

    if len(weak_areas) == 0:
        print("Excellent! All areas are performing well.")

    else:
        print("Areas that need improvement:")

        for area in weak_areas:
            print("-", area)

def save_report(final_score, planned_tasks, completed_tasks,
                study_hours,  focus_score):

    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "study_records.txt"
    )
    now = datetime.now()
    today = now.strftime("%d-%m-%Y")
    current_time = now.strftime("%I:%M:%S %p")
    try:
        with open(file_path, "a", encoding="utf-8") as file:
            file.write("\n--- Daily Study Report ---\n")
            file.write(f"Date: {today}\n")
            file.write(f"Time: {current_time}\n")
            file.write(f"Planned Tasks: {planned_tasks}\n")
            file.write(f"Completed Tasks: {completed_tasks}\n")
            file.write(f"Study Hours: {study_hours}\n")
            file.write(f"Focus Score: {focus_score}\n")
            file.write(f"Final Score: {final_score:.2f}%\n")

        print("\nReport saved successfully!")

    except OSError as error:
        print("File saving error:", error)

def generate_suggestions(completion_percentage, study_hours_score, focus_score):
    print("\n========== SUGGESTIONS ==========")

    print("\nPersonalized Suggestions")

    if completion_percentage < 75:
        print("Try completing your planned tasks step by step.")

    if study_hours_score < 75:
        print("Try following a consistent study schedule.")

    if focus_score < 75:
        print("Try reducing distractions during study time.")

    if (completion_percentage >= 75 and
        study_hours_score >= 75 and
        focus_score >= 75):

        print("Keep following your current study routine.")

def view_previous_records():
    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "study_records.txt"
    )
    
    print("\n========== PREVIOUS RECORDS ==========")
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            records = file.read()

        print("\nPrevious Study Records")

        if records.strip():
            print(records)
        else:
            print("No previous records available.")

    except FileNotFoundError:
        print("No previous records found.")

def search_record_by_date():
    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "study_records.txt"
    )

    search_date = input(
        "\nEnter date to search (DD-MM-YYYY): "
    ).strip()

    # Validate date format
    try:
        datetime.strptime(search_date, "%d-%m-%Y")

    except ValueError:
        print("Invalid date! Please use DD-MM-YYYY format.")
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            records = file.read()

        reports = records.split("--- Daily Study Report ---")

        found = False

        print("\n========== SEARCH RESULTS ==========")

        for report in reports:

            if f"Date: {search_date}" in report:
                print("--- Daily Study Report ---")
                print(report.strip())
                found = True

        if not found:
            print("No record found for this date.")

    except FileNotFoundError:
        print("No previous records found.")


def track_today():
    print("\n========== TRACK TODAY'S PERFORMANCE ==========")
    planned_tasks = get_planned_tasks()
    completed_tasks = get_completed_tasks(planned_tasks)
    study_hours = get_study_hours()
    focus_score = get_focus_score()

    print("\nDaily Summary")
    print("Planned tasks:", planned_tasks)
    print("Completed tasks:", completed_tasks)
    print("Study hours:", study_hours)
    print("Focus score:", focus_score)

    final_score, completion_percentage, study_hours_score = calculate_final_score(
        completed_tasks,
        planned_tasks,
        study_hours,
        focus_score
    )

    generate_final_report(final_score)

    generate_smart_feedback(
        completion_percentage,
        study_hours_score,
        focus_score
    )

    generate_suggestions(
        completion_percentage,
        study_hours_score,
        focus_score
    )

    save_report(
        final_score,
        planned_tasks,
        completed_tasks,
        study_hours,
        focus_score
    )

def main_menu():

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Track Today's Performance")
        print("2. View Previous Records")
        print("3. Search Record by Date")
        print("4. Exit")

        try:
            choice = int(input("\nEnter your choice (1-4): "))

            if choice == 1:
                track_today()

            elif choice == 2:
                view_previous_records()

            elif choice == 3:
                search_record_by_date()

            elif choice == 4:
                print("\nThank you for using STUDYMIRROR!")
                print("Keep Learning, Keep Improving.")
                break

            else:
                print("Invalid choice! Please select 1-4.")

        except ValueError:
            print("Please enter a valid number.")


# Start Program
if __name__ == "__main__":
    main_menu()









