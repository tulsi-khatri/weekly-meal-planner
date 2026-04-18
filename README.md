**AI-Based Weekly Nutrition Planner**

*Overview:*
This project is a basic AI-based nutrition planner that predicts a person’s calorie requirement and generates a weekly meal plan accordingly. The idea was to apply machine learning to a simple real-life problem like diet planning and make it practical by also considering cost and food variety.



*Problem:*
Planning daily meals that are balanced, consistent, and within budget can be difficult. Most people either repeat the same meals or don’t track their calorie intake properly. This project tries to simplify that process using a small ML-based system.



*Approach:*
-> Data:-
I created a dataset using three main features:
.BMI
.Activity level:
.Age

Based on these, each entry is classified into:
.Low calorie need
.Medium calorie need
.High calorie need


-> Model Training:-
I trained and compared multiple models:
.Logistic Regression
.Random Forest
.Decision Tree

To evaluate performance, I used:
.Accuracy
.Cross-validation
.Precision, Recall, and F1-score

The final model is selected based on overall performance.


-> Prediction:-
The user provides:
.Weight
.Height
.Age
.Activity level

From this:
.BMI is calculated
.Model predicts calorie category
.A daily calorie target is assigned


->Meal Planning:-
The weekly meal plan includes:
.Breakfast
.Lunch
.Dinner
.Snacks

Food selection is done in a way that:
.Tries to stay close to the calorie target
.Maintains some variation across days
.Keeps the logic simple and understandable


-> Budget Handling:-
Each food item has a fixed cost.
The total weekly cost is calculated and adjusted if it goes beyond the user’s budget.



*Model Performance:*

The models are compared using both accuracy and cross-validation to get a more stable estimate of performance.
<img width="1792" height="1120" alt="Screenshot 2026-04-19 at 12 28 02 AM" src="https://github.com/user-attachments/assets/a997f374-48f4-4079-a7d0-ea9fb609e3f0" />
The models are compared using both accuracy and cross-validation to get a more stable estimate of perfromance.




*Features:*
.Multiple ML models with comparison
.Calorie prediction based on user input
.Weekly meal plan generation
.Basic budget estimation
.Grocery tracking



*Tech Stack:*
.Python
.NumPy
.Pandas
.Scikit-learn
.Matplotlib



*Limitations:*
.Dataset is synthetic and not real-world
.Meal planning is basic and not personalized in depth
,Does not consider medical conditions or dietary restrictions



*Future Improvements:*
.Use real-world nutrition datasets
.Improve meal selection using optimization
.Add nutritional breakdown (protein, carbs, fats)
.Add simple UI for better usability
.Include more visualizations



*Conclusion:*
This project helped me understand how machine learning can be applied beyond just model training. It combines prediction with a practical output, making it more useful than a typical ML demo.



*Author:*
Tulsi Khatri
BTech Student | Aspiring AI-ML Engineer

