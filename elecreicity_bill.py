import csv
import matplotlib.pyplot as plt

months = []
units_list = []
bills = []

# Bill Calculation Function
def calculate_bill(units):

    if units <= 100:
        return units * 1.5

    elif units <= 200:
        return (100 * 1.5) + ((units - 100) * 2.5)

    else:
        return (
            (100 * 1.5)
            + (100 * 2.5)
            + ((units - 200) * 4)
        )

print("=" * 50)
print("SMART ELECTRICITY BILL PREDICTOR")
print("=" * 50)

for i in range(6):

    month = input(f"\nEnter Month {i+1}: ")
    units = int(input("Units Consumed: "))

    bill = calculate_bill(units)

    months.append(month)
    units_list.append(units)
    bills.append(bill)

# Analytics
avg_units = sum(units_list) / len(units_list)
avg_bill = sum(bills) / len(bills)

# Prediction
predicted_units = sum(units_list[-3:]) / 3
predicted_bill = calculate_bill(predicted_units)

print("\n----- ANALYTICS -----")
print(f"Average Units: {avg_units:.2f}")
print(f"Average Bill : ₹{avg_bill:.2f}")

print("\n----- PREDICTION -----")
print(f"Predicted Units : {predicted_units:.2f}")
print(f"Predicted Bill  : ₹{predicted_bill:.2f}")

# CSV Export
with open(
    "electricity_report.csv",
    "w",
    newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow(
        ["Month", "Units", "Bill"]
    )

    for m, u, b in zip(
        months,
        units_list,
        bills
    ):
        writer.writerow(
            [m, u, round(b, 2)]
        )

print("\nCSV Report Generated!")

# Graph
plt.figure(figsize=(8, 5))

plt.plot(
    months,
    units_list,
    marker="o"
)

plt.title(
    "Monthly Electricity Usage"
)

plt.xlabel("Month")
plt.ylabel("Units")

plt.grid(True)

plt.show()