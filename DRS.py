def get_bmi(weight, height):
    return weight / (height ** 2)

def diet_recommendation(age, bmi, activity):
    if bmi < 18.5:
        diet = "High-protein and calorie-rich diet."
    elif 18.5 <= bmi < 25:
        diet = "Balanced diet with fruits, veggies, and lean protein."
    elif 25 <= bmi < 30:
        diet = "Low-carb and high-fiber diet."
    else:
        diet = "Calorie-deficit diet with more greens and low sugar."

    if activity == "low":
        diet += " Reduce portion sizes and walk daily."
    elif activity == "medium":
        diet += " Maintain moderate meal portions."
    elif activity == "high":
        diet += " Increase carb intake for energy."

    return diet


# --- Main Program ---
print("SMART DIET RECOMMENDER")
age = int(input("Enter your age: "))
weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (m): "))
activity = input("Enter activity level (low/medium/high): ").lower()

bmi = get_bmi(weight, height)
print(f"\nYour BMI is: {bmi:.2f}")
recommendation = diet_recommendation(age, bmi, activity)
print("Recommended Diet Plan:", recommendation)
