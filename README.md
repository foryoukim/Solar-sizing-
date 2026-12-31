# Solar sizing tool for a house in Mali

**[☀️ Open the web app](https://solar-sizing-tool.streamlit.app/)**

[View the project brief (PDF)](doc/Solar_sizing_project_sheet.pdf)

## Problem

Know how many panels and batteries are needed for a house.

## Inputs

City, appliances, hours of use, days of autonomy, prices.

## Outputs

Daily consumption, number of panels, battery capacity, estimated cost.

## Success

The tool produces the same results as my hand calculation.

## Results (4-person household in Bamako)

* Consumption: 11.21 kWh/day
* Lowest-month sun hours (August): 5.34 h/day
* Solar capacity: 2.80 kWp, i.e., 7 × 450 W panels
* Battery: 17.5 kWh LiFePO4 (required: 15.56 kWh)
* Inverter: 3 kW hybrid (calculated minimum: 2,108 W)
* Estimated cost: 2,326,400 FCFA

## Data source

[NASA POWER](https://power.larc.nasa.gov/api/temporal/climatology/point?parameters=ALLSKY_SFC_SW_DWN&community=RE&longitude=-8&latitude=12.65&format=JSON), monthly averages on a horizontal surface.

## Aperçu of the application

[appreciate)](capture-application.jpg)

## Run the app

```bash
python -m pip install streamlit pandas requests
python -m streamlit run app.py

```

## Limitations

* Monthly averages do not capture several cloudy days in a row.
* The inverter minimum excludes the pump and the iron.
* Motor starting surges and hardware compatibility still need to be verified.
* The refrigerator and freezer can draw more in extreme heat.
* Prices collected in December 2026 from Solaire Sugu (Mali), Carrefour Dibida (Mali), and a local solar quote/invoice in Bamako (October 2026).
* The installation must be inspected by a qualified electrician.
