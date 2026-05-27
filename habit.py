# class Habit:

#     def __init__(self, name, category):

#         self.name = name
#         self.category = category
#         self.streak = 0
#         self.completed_today = False
class Habit:
        def __init__(self, Habits, category):

            self.habits = Habits
            self.category = category
            # self.streak = 0
            # self.completed_today = False
        def __repr__(self):
              return f"<Habit: {self.habits}, {self.category} >"