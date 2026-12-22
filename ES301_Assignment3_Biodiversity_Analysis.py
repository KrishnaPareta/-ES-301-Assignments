# ES-301 Assignment 3: Biodiversity Assessment and Conservation Analysis
import matplotlib.pyplot as plt

# Example dataset: species name, group, population, conservation category
species_data = [
    {"name": "Neem", "group": "Plant", "population": 120, "category": "Common"},
    {"name": "Peepal", "group": "Plant", "population": 80, "category": "Common"},
    {"name": "Banyan", "group": "Plant", "population": 45, "category": "Common"},
    {"name": "Tiger", "group": "Animal", "population": 8, "category": "Endangered"},
    {"name": "House Sparrow", "group": "Animal", "population": 25, "category": "Common"},
    {"name": "Indian Vulture", "group": "Animal", "population": 5, "category": "Endangered"},
    {"name": "Mahua", "group": "Plant", "population": 18, "category": "Endemic"}
]

print("BIODIVERSITY ASSESSMENT AND CONSERVATION ANALYSIS")
print("-" * 65)
print(f"{'Species':<20}{'Group':<10}{'Population':>12}{'Category':>18}")
for item in species_data:
    print(f"{item['name']:<20}{item['group']:<10}"
          f"{item['population']:>12}{item['category']:>18}")

total_species = len(species_data)
total_population = sum(item["population"] for item in species_data)
endangered_count = sum(1 for item in species_data
                       if item["category"].lower() == "endangered")
endangered_percentage = (endangered_count / total_species) * 100

lowest = min(species_data, key=lambda item: item["population"])

print("\\nSUMMARY")
print("Total species:", total_species)
print("Total population:", total_population)
print("Endangered species:", endangered_count)
print(f"Percentage of endangered species: {endangered_percentage:.2f}%")
print(f"Lowest recorded population: {lowest['name']} ({lowest['population']})")

print("\\nCONSERVATION SUGGESTIONS")
for item in species_data:
    if item["category"].lower() == "endangered":
        print(f"- {item['name']}: protect habitat, prevent hunting and support monitoring.")
    elif item["category"].lower() == "endemic":
        print(f"- {item['name']}: conserve its local habitat and prevent habitat loss.")
print("- For common species: maintain green spaces and avoid unnecessary tree cutting.")

names = [item["name"] for item in species_data]
populations = [item["population"] for item in species_data]
plt.figure(figsize=(10, 5))
plt.bar(names, populations)
plt.xlabel("Species")
plt.ylabel("Recorded population (individuals)")
plt.title("Recorded Population of Plant and Animal Species")
plt.xticks(rotation=25, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("biodiversity_population.png")
print("\\nGraph saved as 'biodiversity_population.png'.")
plt.show()
