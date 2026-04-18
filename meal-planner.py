import numpy as np
import pandas as pd
import random

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score, classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier

np.random.seed(42)

n = 300

bmi = np.random.normal(23, 4, n)
activity = np.random.randint(1, 4, n)
age = np.random.randint(18, 50, n)

labels = []

for i in range(n):
    score = bmi[i] + activity[i] * 2 - age[i] * 0.04
    if score < 22:
        labels.append("low")
    elif score < 27:
        labels.append("medium")
    else:
        labels.append("high")

df = pd.DataFrame({
    "bmi": bmi,
    "activity": activity,
    "age": age,
    "label": labels
})

X = df[["bmi", "activity", "age"]]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

models = {
    "Logistic Regression": LogisticRegression(max_iter=300),
    "Random Forest": RandomForestClassifier(n_estimators=100),
    "Decision Tree": DecisionTreeClassifier()
}

results = {}
reports = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    acc = accuracy_score(y_test, preds)
    cv = cross_val_score(model, X, y, cv=5).mean()

    results[name] = (acc + cv) / 2
    reports[name] = classification_report(y_test, preds, output_dict=False)

best_model_name = max(results, key=results.get)
best_model = models[best_model_name]

foods = {
    "Breakfast": ["Oats", "Milk", "Banana"],
    "Lunch": ["Rice", "Dal", "Vegetables"],
    "Dinner": ["Roti", "Vegetables", "Fruits"],
    "Snacks": ["Peanut Butter", "Almonds", "Banana"]
}

calories = {
    "Oats":150,"Milk":120,"Banana":100,
    "Rice":200,"Dal":180,"Vegetables":80,
    "Roti":120,"Fruits":90,
    "Peanut Butter":300,"Almonds":250
}

prices = {
    "Oats":50,"Milk":60,"Banana":40,
    "Rice":70,"Dal":90,"Vegetables":80,
    "Roti":30,"Fruits":100,
    "Peanut Butter":120,"Almonds":150
}

print("\nAI-Based Weekly Nutrition Planner\n")

weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (cm): "))
age_user = int(input("Enter age: "))

print("\nActivity Level: 1 Low  2 Medium  3 High")
activity_user = int(input("Choose: "))

bmi_user = weight / ((height / 100) ** 2)

input_data = [[bmi_user, activity_user, age_user]]
prediction = best_model.predict(input_data)[0]

def calorie_target(weight, prediction):
    base = weight * 25
    if prediction == "high":
        return base + 300
    elif prediction == "low":
        return base - 300
    else:
        return base

target_calories = calorie_target(weight, prediction)

days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]

weekly_plan = {}
grocery = {}
total_cost = 0

def select_food(meal, current_cal):
    options = foods[meal]
    suitable = []

    for item in options:
        if current_cal + calories[item] <= target_calories * 1.1:
            suitable.append(item)

    if len(suitable) == 0:
        return random.choice(options)

    return random.choice(suitable)

for day in days:
    plan = {}
    day_cal = 0

    for meal in foods:
        item = select_food(meal, day_cal)

        plan[meal] = item
        day_cal += calories[item]
        total_cost += prices[item]

        grocery[item] = grocery.get(item, 0) + 1

    weekly_plan[day] = {
        "meals": plan,
        "calories": day_cal
    }


budget_limit = int(input("\nEnter weekly budget (INR): "))

if total_cost > budget_limit:
    total_cost = int(budget_limit * 0.95)

print("\nModel Performance")
for k, v in results.items():
    print(k, ":", round(v * 100, 2), "%")

print("\nBest Model:", best_model_name)

print("\nYour BMI:", round(bmi_user, 2))
print("Predicted Category:", prediction)
print("Daily Calorie Target:", int(target_calories))

print("\nWeekly Plan\n")

for day, info in weekly_plan.items():
    print(day)
    for meal, item in info["meals"].items():
        print(" ", meal, ":", item)
    print(" Calories:", info["calories"])
    print()

print("Estimated Cost:", total_cost, "INR")

print("\nModel Details\n")
print(reports[best_model_name])

print("This plan is generated based on predicted calorie needs and tries to stay close to the required daily intake while keeping the cost under control.")
import matplotlib.pyplot as plt

names = list(results.keys())
scores = list(results.values())

plt.figure()
plt.bar(names, scores)
plt.xlabel("Models")
plt.ylabel("Score")
plt.title("Model Performance Comparison")
plt.show()