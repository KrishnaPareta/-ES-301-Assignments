# ES-301 Assignment 4: Environmental Pollution Monitoring and Analysis
import matplotlib.pyplot as plt

print("ENVIRONMENTAL POLLUTION MONITORING AND ANALYSIS")
print("-" * 55)

def get_number(prompt, minimum=None):
    while True:
        try:
            value = float(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Value must be at least {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")

aqi = get_number("Enter Air Quality Index (AQI): ", 0)
ph = get_number("Enter water pH (0 to 14): ", 0)
while ph > 14:
    print("pH must be between 0 and 14.")
    ph = get_number("Enter water pH (0 to 14): ", 0)
turbidity = get_number("Enter water turbidity (NTU): ", 0)
do = get_number("Enter dissolved oxygen (mg/L): ", 0)
noise = get_number("Enter noise level (dB): ", 0)

# Reference limits are entered so the assessment can be adapted to the
# standards or limits specified by the teacher/local authority.
turbidity_limit = get_number("Enter reference turbidity limit (NTU): ", 0.01)
minimum_do = get_number("Enter reference minimum dissolved oxygen (mg/L): ", 0.01)
noise_limit = get_number("Enter permissible noise limit (dB): ", 0.01)

# Indian AQI category bands
if aqi <= 50:
    aqi_category = "Good"
elif aqi <= 100:
    aqi_category = "Satisfactory"
elif aqi <= 200:
    aqi_category = "Moderate"
elif aqi <= 300:
    aqi_category = "Poor"
elif aqi <= 400:
    aqi_category = "Very Poor"
else:
    aqi_category = "Severe"

ph_ok = 6.5 <= ph <= 8.5
turbidity_ok = turbidity <= turbidity_limit
do_ok = do >= minimum_do
noise_ok = noise <= noise_limit

print("\\nANALYSIS REPORT")
print(f"Air quality: {aqi_category} (AQI = {aqi:.1f})")
print(f"Water pH: {'Within' if ph_ok else 'Outside'} reference range 6.5-8.5")
print(f"Turbidity: {'Within' if turbidity_ok else 'Above'} entered reference limit")
print(f"Dissolved oxygen: {'Meets' if do_ok else 'Below'} entered minimum reference")
print(f"Noise: {'Within' if noise_ok else 'Above'} permissible limit")

# Normalized scores allow comparison of exceedance relative to each
# entered reference value; these are screening scores, not official indices.
severity = {
    "Air (AQI above 100)": max(0, (aqi - 100) / 100),
    "Water pH deviation": max(0, 6.5 - ph, ph - 8.5),
    "Water turbidity": max(0, (turbidity - turbidity_limit) / turbidity_limit),
    "Low dissolved oxygen": max(0, (minimum_do - do) / minimum_do),
    "Noise": max(0, (noise - noise_limit) / noise_limit)
}
flagged = [name for name, score in severity.items() if score > 0]
if flagged:
    most_concerning = max(severity, key=severity.get)
    print("Parameters requiring attention:", ", ".join(flagged))
    print("Highest relative exceedance:", most_concerning)
else:
    print("No entered parameter exceeds the selected screening references.")

print("\\nPREVENTION AND CONTROL MEASURES")
print("- Use public transport, clean fuels and control vehicle emissions.")
print("- Treat wastewater and prevent dumping into water bodies.")
print("- Reduce dust and improve green cover.")
print("- Avoid unnecessary honking and control loudspeaker volume.")

labels = ["AQI / 100", "pH deviation", "Turbidity ratio", "DO deficit ratio", "Noise ratio"]
values = [
    max(0, aqi - 100) / 100,
    max(0, 6.5 - ph, ph - 8.5),
    max(0, turbidity - turbidity_limit) / turbidity_limit,
    max(0, minimum_do - do) / minimum_do,
    max(0, noise - noise_limit) / noise_limit
]
plt.figure(figsize=(9, 5))
plt.bar(labels, values)
plt.ylabel("Relative screening score")
plt.title("Environmental Parameters Requiring Attention")
plt.xticks(rotation=15, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("pollution_analysis.png")
print("\\nGraph saved as 'pollution_analysis.png'.")
plt.show()
