# Inputs
# number of people in mess
# total cost of food whole month
# total numbers of meal whole month
# how many meals taken by persons

# Outputs
# meal cost for each person


total_food_cost = int(input("Total Food Cost: "))
total_members = int(input("Total Members: "))


person_data = []  # Initialize an empty list to store the data
for i in range(total_members):
    person_input_str = input(f"Enter Meal Count for {i + 1}th person: ")
    person_data.append(int(person_input_str))

total_meal_count = sum(person_data)

meal_cost = total_food_cost // total_meal_count
print("Meal Cost: ", meal_cost)

for person_number, amount in enumerate(person_data, start=1):
    print(f"Person {person_number} will pay BDT {amount*meal_cost}tk")
