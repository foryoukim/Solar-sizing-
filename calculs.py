import math

appliances = [
    ("Lamps", 8, 9, 5.5),
    ("Fans", 3, 55, 12),
    ("Television", 1, 75, 5),
    ("Decoder", 1, 20, 5),
    ("Chargers", 4, 12, 2),
    ("Computer", 1, 73, 4),
    ("Air conditioner", 1, 977, 6),
    ("Pump", 1, 370, 1),
    ("Iron", 1, 1200, 0.25),
    ("Router", 1, 6, 24),
]
FRIDGE_KWH_YEAR = 168
FREEZER_KWH_YEAR = 303
P_SIMULTANEOUS = 1686

total_wh = sum(n * p * h for _, n, p, h in appliances)
total_wh += (FRIDGE_KWH_YEAR + FREEZER_KWH_YEAR) * 1000 / 365
E = total_wh / 1000

kwp = E / (5 * 0.75)
panels = math.ceil(kwp / 0.45)
battery = E * 1 / (0.80 * 0.90)
inverter = P_SIMULTANEOUS * 1.25

print(f"Consumption: {E:.2f} kWh/day")
print(f"Solar capacity: {kwp:.2f} kWp")
print(f"Panels: {panels}")
print(f"Battery: {battery:.2f} kWh")
print(f"Minimum inverter: {inverter:.0f} W")
