# ES-301 Assignment 5: Rainwater Harvesting and Water Conservation Calculator
import matplotlib.pyplot as plt

def get_positive_number(prompt, allow_zero=False):
    while True:
        try:
            value = float(input(prompt))
            if value < 0 or (value == 0 and not allow_zero):
                print("Please enter a positive value.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")

print("RAINWATER HARVESTING AND WATER CONSERVATION CALCULATOR")
print("-" * 60)

area = get_positive_number("Enter rooftop area (square metres): ")
rainfall = get_positive_number("Enter annual rainfall (mm): ", allow_zero=True)

while True:
    efficiency_percent = get_positive_number(
        "Enter collection efficiency (percentage, 0 to 100): ", allow_zero=True
    )
    if efficiency_percent <= 100:
        break
    print("Efficiency cannot be more than 100%.")

people = get_positive_number("Enter number of people: ")
daily_consumption = get_positive_number(
    "Enter daily water consumption per person (litres): ", allow_zero=True
)

# Convert percentage to decimal and calculate harvested volume in cubic metres.
efficiency = efficiency_percent / 100
harvested_volume = (area * rainfall * efficiency) / 1000

# Annual demand: litres per day * 365, converted to cubic metres.
annual_demand = (people * daily_consumption * 365) / 1000

if annual_demand > 0:
    demand_covered = (harvested_volume / annual_demand) * 100
else:
    demand_covered = 0

print("\\nRAINWATER HARVESTING SUMMARY")
print(f"Rooftop area: {area:.2f} m^2")
print(f"Annual rainfall: {rainfall:.2f} mm")
print(f"Collection efficiency: {efficiency_percent:.2f}%")
print(f"Potential rainwater harvested: {harvested_volume:.2f} m^3")
print(f"Annual water demand: {annual_demand:.2f} m^3")
print(f"Water demand fulfilled: {demand_covered:.2f}%")

if harvested_volume >= annual_demand and annual_demand > 0:
    print("The estimated harvested rainwater can meet the calculated annual demand.")
else:
    print("The estimated harvested rainwater can meet only part of the annual demand.")

print("\\nWATER CONSERVATION MEASURES")
print("- Keep rooftops and gutters clean.")
print("- Install a suitable filter and storage or recharge system.")
print("- Repair leaking taps and pipes.")
print("- Reuse suitable treated water for gardening and cleaning.")

plt.figure(figsize=(7, 5))
plt.bar(["Rainwater harvested", "Annual water demand"],
        [harvested_volume, annual_demand])
plt.ylabel("Water volume (cubic metres per year)")
plt.title("Rainwater Harvesting Potential vs Annual Demand")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("rainwater_harvesting.png")
print("\\nGraph saved as 'rainwater_harvesting.png'.")
plt.show()
