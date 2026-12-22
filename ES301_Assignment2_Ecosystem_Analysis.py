# ES-301 Assignment 2: Ecosystem Analysis - Food Chain and Energy Flow
import matplotlib.pyplot as plt

ecosystems = {
    "Forest": 10000.0,
    "Grassland": 8000.0
}
levels = ["Producers", "Primary Consumers", "Secondary Consumers", "Tertiary Consumers"]

print("ECOSYSTEM ANALYSIS - FOOD CHAIN AND ENERGY FLOW")
print("-" * 55)

for ecosystem in ecosystems:
    while True:
        try:
            value = float(input(f"Enter initial producer energy for {ecosystem} (kJ): "))
            if value < 0:
                print("Energy cannot be negative.")
                continue
            ecosystems[ecosystem] = value
            break
        except ValueError:
            print("Please enter a valid number.")

results = {}
for ecosystem, initial_energy in ecosystems.items():
    available = [initial_energy]
    for _ in range(3):
        available.append(available[-1] * 0.10)
    lost = [available[i] - available[i + 1] for i in range(3)]
    lost.append(available[3] - 0)  # energy not transferred beyond tertiary level
    results[ecosystem] = (available, lost)

for ecosystem, (available, lost) in results.items():
    print(f"\\n{ecosystem.upper()} ECOSYSTEM")
    print(f"{'Trophic Level':<25}{'Energy Available (kJ)':>22}{'Energy Lost (kJ)':>20}")
    for i, level in enumerate(levels):
        loss_text = f"{lost[i]:.2f}" if i < 3 else "N/A"
        print(f"{level:<25}{available[i]:>22.2f}{loss_text:>20}")

print("\\nCOMPARISON")
for ecosystem, (available, _) in results.items():
    print(f"{ecosystem}: {available[0]:.2f} kJ at producers, "
          f"{available[3]:.2f} kJ at tertiary consumers")

x = range(len(levels))
width = 0.35
plt.figure(figsize=(9, 5))
plt.bar([i - width/2 for i in x], results["Forest"][0], width, label="Forest")
plt.bar([i + width/2 for i in x], results["Grassland"][0], width, label="Grassland")
plt.xticks(list(x), levels, rotation=12)
plt.ylabel("Energy available (kJ)")
plt.title("Energy Flow in Forest and Grassland Ecosystems")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("ecosystem_energy_flow.png")
print("\\nGraph saved as 'ecosystem_energy_flow.png'.")
plt.show()
