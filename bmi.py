# BMI Calculator

def calculate_bmi(weight, height):
    return weight / (height ** 2)

while True:
    print("\n--- BMI Calculator ---")
    try:
        weight = float(input("Enter your weight (kg): "))
        height = float(input("Enter your height (m): "))

        bmi = calculate_bmi(weight, height)

        print(f"\nYour BMI is: {bmi:.2f}")

        # BMI categories
        if bmi < 18.5:
            print("Category: Underweight")
        elif 18.5 <= bmi < 24.9:
            print("Category: Normal weight")
        elif 25 <= bmi < 29.9:
            print("Category: Overweight")
        else:
            print("Category: Obese")

    except ValueError:
        print("❌ Invalid input! Please enter numbers only.")

    again = input("\nDo you want to calculate again? (y/n): ").lower()
    if again != "y":
        print("👋 Exiting program. Stay healthy!")
        break
