from habit import Habit
# from dataclasses import dataclass

# @dataclass
# class Habit:
#     Habits: str
#     category: str


def main():
    print("🎯Habit tracker running")

    habit_tracker_file_path = "habits_track.csv"
    habit = get_user_habit()
    save_habit_to_file(habit,habit_tracker_file_path)
    weekly_summary(habit_tracker_file_path)



def get_user_habit():
    print("👩Getting user habit input")
    habit_name = input("Enter the Habit to track: ")
    print(f"You have enter: {habit_name}")
    habit_category = [
        "🏥Health",
        "📝Learning",
        "🚀Discipline",
        "👩‍💻Productivity",
        "🧠Mental"
    ]

    while True:

        print("\nSelect category:")

        for idx, category in enumerate(habit_category, start=1):

            print(f"{idx}. {category}")

        try:

            choice = int(input("Enter choice: ")) - 1#for adj 0 base idx

            if choice in range(len(habit_category)):

                selected_category = habit_category[choice]

                new_habit = Habit(

                    Habits = habit_name,

                    category = selected_category

                )

                return new_habit

            else:

                print("Invalid number.")

        except ValueError:

            print("Please enter numbers only.")

def save_habit_to_file(habit : Habit,habit_tracker_file_path):
    print(f"Saving habit to file: {habit} to {habit_tracker_file_path}")
    with open(habit_tracker_file_path,"a") as f:
        f.write(f"{habit.habits},{habit.category}\n")

def weekly_summary(habit_tracker_file_path):
    print("Weekly summary of habit")
    try:

        with open(habit_tracker_file_path, "r") as f:

            lines = f.readlines()

            if not lines:

                print("No habits tracked yet.")

                return

            total_habits = 0

            category_count = {}

            for line in lines:

                line = line.strip()

                if not line:

                    continue

                habit_name, category = line.split(",")

                total_habits += 1

                if category in category_count:

                    category_count[category] += 1

                else:

                    category_count[category] = 1

            print(f"\n✅ Total Habits Tracked: {total_habits}")

            print("\n📂 Habits By Category:")

            for category, count in category_count.items():

                print(f"{category}: {count}")

    except FileNotFoundError:

        print("No habit file found yet.")
if __name__ == "__main__":
    main()