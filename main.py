import json
from datetime import datetime
def create_record(date, skill, minutes, score):
    """create and return the study record"""
    record_data = {
        "date": date,
        "skill": skill,
        "minutes": minutes,
        "score": score
    }
    return record_data
def calculate_total_minutes(study_records):
    """Calculate and return the total study time in minutes."""
    total_minutes=0
    for record_data in study_records:
        total_minutes = total_minutes + record_data["minutes"]
    return total_minutes
def display_records(study_records):
    """display all od the study records."""
    if len(study_records)==0:
        print("No study records found.")
    else:
        for record_data in study_records:
            print("Date:",record_data["date"])
            print("Skill", record_data["skill"])
            print("Minutes:", record_data["minutes"])
            print("Score:",record_data["score"])
            print()
def save_records(study_records):
    """save the study records to JSON."""
    with open("records.json","w") as file:
        json.dump(study_records,file,indent=4)
def load_records():
    """read the study records from JSON."""
    try:
        with open("records.json", "r") as file:
            data = json.load(file)
        return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: records.json is corrupted.")
        raise SystemExit(1)
def get_valid_date():
    """get the valid date."""
    while True:
        date=input("Enter date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Invalid date.Please try again.")
def get_valid_skill():
    """get the valid IELTS Skill."""
    valid_skills=["Listening","Reading","Writing","Speaking"]
    while True:
        skill=input("Enter skill:").strip().title()
        if skill in valid_skills:
            return skill
        else:
            print("Invalid skill.Please try again.")
def get_valid_minutes():
    """get the valid study time."""
    while True:
        try:
            minutes=int(input("Enter minutes: "))
            if minutes>0:
                return minutes
            else:
                print("Invalid minutes.Please try again.")
        except ValueError:
            print("Please enter a valid integer.")
def get_valid_score():
    """get the valid Band Score."""
    while True:
        try:
            score=float(input("Enter score: "))
            if score>=0 and score<=9 and score % 0.5 ==0:
                return score
            else:
                print("Invalid score.Please try again.")
        except ValueError:
            print("Please enter a valid number.")
def add_record(study_records):
    """add and save the study records."""
    date=get_valid_date()
    skill=get_valid_skill()
    minutes=get_valid_minutes()
    score=get_valid_score()
    record=create_record(date,skill,minutes,score)
    study_records.append(record)
    save_records(study_records)
    print("Record added successfully!")
def display_menu():
    """display the menu."""
    print("==============================")
    print("     IELTS STUDY TRACKER")
    print("==============================")
    print("1. Add Study Record")
    print("2. View All Records")
    print("3. View Total Study Time")
    print("4. Exit")
def main():
    study_records=load_records()
    while True:
      display_menu()
      choice=input("Enter your choice: ")
      if choice == "1":
        add_record(study_records)
      elif choice == "2":
        display_records(study_records)
      elif choice == "3":
        total=calculate_total_minutes(study_records)
        print("Total Study Time:",total,"minutes")
      elif choice == "4":
        print("Goodbye")
        break
      else:
        print("Invalid choice.Please try again.")
if __name__ == "__main__":
    main()