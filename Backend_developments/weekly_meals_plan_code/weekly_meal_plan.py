import os
import random
import csv
import datetime

"""
    This program allows users to create a weekly meal plan either manually or randomly.
    Users can view the meal plan, which includes the total calories and protein for the week.
    The meal plan can also be saved to a CSV file for future reference.
"""


class MealsPlan:
    meal_plan_date = datetime.date.today().strftime("%Y-%m-%d")

    meals_data = {
        "chicken": {"calories": 250, "protein": 27},
        "eggs": {"calories": 155, "protein": 13},
        "fish": {"calories": 206, "protein": 22},
        "paneer": {"calories": 265, "protein": 18},
        "soya_chunks": {"calories": 345, "protein": 52},
        "veg_salad": {"calories": 80, "protein": 3},
        "fruits": {"calories": 95, "protein": 1}
    }

    def __init__(self, name):
        self.name = name
        self.plan = {}

    def create_manual_plan(self):

        meals = list(self.meals_data.keys())

        for i in range(1, 8):

            print("\nAvailable meals:", ", ".join(sorted(meals)))

            while True:
                choice = input(f"Choose meal for Day {i}: ").strip().lower()

                if choice not in meals:
                    print("Invalid meal. Try again.")
                else:
                    self.plan[f"Day {i}"] = choice
                    meals.remove(choice)
                    break

    def generate_random_plan(self):

        meals = list(self.meals_data.keys())
        random.shuffle(meals)

        for i in range(7):
            self.plan[f"Day {i+1}"] = meals[i]

    def show_plan(self):

        total_calories = 0
        total_protein = 0

        print("\nWeekly Meal Plan\n")

        for day, meal in self.plan.items():

            cal = self.meals_data[meal]["calories"]
            pro = self.meals_data[meal]["protein"]

            total_calories += cal
            total_protein += pro

            print(f"{day:<6} -> {meal:<12} | {cal} cal | {pro}g protein")

        print("\nTotal Weekly Nutrition")
        print(f"Calories: {total_calories}")
        print(f"Protein : {total_protein}g")

    def save_csv(self):
        folder_loc = r"D:\PythonProjects\Git_Projects\backend_development\weekly_meals_plan_code\meal_plan"
        os.makedirs(folder_loc, exist_ok=True)
        file_name = os.path.join(folder_loc, f"{self.name}_meal_plan_{MealsPlan.meal_plan_date}.csv")
        file_exists = os.path.isfile(file_name)

        with open(file_name, "a", newline="") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["Day", "Meal", "Calories", "Protein"])

            for day, meal in self.plan.items():
                cal = self.meals_data[meal]["calories"]
                pro = self.meals_data[meal]["protein"]

                writer.writerow([day, meal, cal, pro])

        print("Meal plan saved to meal_plan.csv")


def main():

    name = input("Enter your name: ")
    planner = MealsPlan(name)

    while True:

        print("\nMeal Planner Menu")
        print("1. Create meal plan manually")
        print("2. Generate random meal plan")
        print("3. Show meal plan")
        print("4. Save plan to CSV")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            planner.create_manual_plan()

        elif choice == "2":
            planner.generate_random_plan()
            print("Random meal plan generated.")

        elif choice == "3":
            planner.show_plan()

        elif choice == "4":
            planner.save_csv()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()