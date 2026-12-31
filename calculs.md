# Hand calculations: 4-person household in Bamako

## 1. Energy balance (hot season)

### Daily energy balance sheet (Bamako, hot period)

| Appliance | Count | Power (W) | Daytime hours (6 a.m.–6 p.m.) | Nighttime hours | Energy (Wh) |
| --- | --- | --- | --- | --- | --- |
| Lamps (LED) | 8 | 9 | 0.5 | 5 | 396.0 |
| Fans | 3 | 55 | 6 | 6 | 1,980.0 |
| Television | 1 | 75 | 1 | 4 | 375.0 |
| Decoder | 1 | 20 | 1 | 4 | 100.0 |
| Phone chargers (5 V × 2 A = 10 W DC, 12 W AC) | 4 | 12 | 1 | 1 | 96.0 |
| Computer (19.5 V × 3.33 A ≈ 65 W DC, 73 W AC) | 1 | 73 | 3 | 1 | 292.0 |
| Refrigerator (168 kWh/year) | 1 | — | 12 | 12 | 460.3 |
| Freezer (303 kWh/year) | 1 | — | 12 | 12 | 830.1 |
| Air conditioner (12,000 BTU/h inverter) | 1 | 977 | 2 | 4 | 5,862.0 |
| Water pump | 1 | 370 | 1 | 0 | 370.0 |
| Iron | 1 | 1,200 | 0.25 | 0 | 300.0 |
| Other: Wi-Fi router | 1 | 6 | 12 | 12 | 144.0 |
| **Total per day** |  |  |  |  | **11,205.4 Wh** |

**Total:** 11,205.4 Wh, or **11.21 kWh per day**.

### Details of adjustments made relative to the original report

* **Refrigerator:** (168 × 1,000) ÷ 365 = **460.3 Wh/d** (removed the +25% heat surcharge).
* **Freezer:** (303 × 1,000) ÷ 365 = **830.1 Wh/d** (removed the +25% heat surcharge).
* **Air conditioner:** 1 × 977 × (2 + 4) = **5,862.0 Wh/d** (removed the +15% heat surcharge to keep the rated manufacturer power of 977 W).

## 2. Panel sizing

| Item | Calculation | Result |
| --- | --- | --- |
| Consumption (E) | already calculated | **11.21 kWh** |
| Peak sun hours (H) | provisional value | **5 h** |
| Efficiency (R) | fixed | **0.75** |
| Solar capacity | 11.21 ÷ (5 × 0.75) = 11.21 ÷ 3.75 | **2.99 kWp** |
| Power per panel | fixed | **0.45 kWp** |
| Number of panels | 2.99 ÷ 0.45 = 6.64, rounded up | **7 panels** |

## 3. Battery sizing

| Item | Calculation | Result |
| --- | --- | --- |
| Autonomy (A) | fixed | **1 day** |
| Depth of discharge (D) | fixed | **0.80** |
| Battery efficiency (B) | fixed | **0.90** |
| Required capacity | 11.21 × 1 ÷ (0.80 × 0.90) = 11.21 ÷ 0.72 | **15.57 kWh** |

## 4. Inverter sizing

| Appliance | Simultaneous? | Total power (W) |
| --- | --- | --- |
| Lamps (8 × 9 W) | ☑ | **72 W** |
| Fans (3 × 55 W) | ☑ | **165 W** |
| Television + decoder (75 W + 20 W) | ☑ | **95 W** |
| Chargers + computer + router (4 × 12 W + 73 W + 6 W) | ☑ | **127 W** |
| Refrigerator (running power from report) | ☑ | **100 W** |
| Freezer (running power from report) | ☑ | **150 W** |
| Air conditioner (rated) | ☑ | **977 W** |
| Water pump | ☐ (shifted) | **0 W** (370 W if checked) |
| Iron | ☐ (shifted) | **0 W** (1,200 W if checked) |
| **Total (P)** |  | **1,686 W** |
| **Minimum inverter** | 1,686 × 1.25 | **2,107.5 W** |

## 5. System settings already fixed

* **Autonomy:** 1 day (24 h)
* **Storage:** Lithium battery (LiFePO4)
* **System type:** off-grid photovoltaic system
