# Empirical Analysis of Hourly PM2.5 Concentrations in Kolkata

An empirical investigation into **168 consecutive hours** of fine particulate matter (**PM2.5**) ambient air quality data from the **Kolkata Central Monitoring Station** (July 20–26, 2026). This project integrates automated data ingestion via the **OpenAQ API**, time-series data aggregation, diurnal cycle decomposition, and statistical benchmarking against national (**NAAQS**) and international (**WHO**) air quality standards.

This study was published as a feature article in the **AirWeShare Gazette**.

---

## 1. Executive Summary & Findings

- **Baseline Exposure:** The 24-hour rolling average concentration remained stable at **64–66 µg/m³** across the 168-hour observation window. This continuously exceeded India's **National Ambient Air Quality Standard (NAAQS)** 24-hour threshold of **60 µg/m³** and represented exposure **more than four times** higher than the **World Health Organization (WHO)** 24-hour safety guideline (**15 µg/m³**).

- **Midday Convective Peak (~12:00 PM):** Diurnal decomposition revealed a pronounced midday spike averaging **~88.8 µg/m³**, driven by daytime vehicular traffic, commercial activity, and urban construction particulate suspension.

- **Nocturnal Inversion Peak (~00:00 AM):** A secondary peak of **~89.6 µg/m³** occurs near midnight, attributable to nocturnal atmospheric boundary layer collapse trapping surface emissions under a temperature inversion.

- **Diurnal Trough (~19:00 PM):** Minimum daily concentrations averaged **~41.2 µg/m³**, identifying an optimal time window for reduced personal exposure during outdoor activity.

---

## 2. Project Architecture & Pipeline

```text
Data Ingestion (fetch_data.py via OpenAQ API)
  └──> Raw Dataset (data/kolkata_pm25_data.csv)
        ├──> Chart 1 Pipeline (chart1.py)
        │      └──> kolkata_7day_trend.png
        └──> Chart 2 Pipeline (chart2.py)
               └──> kolkata_diurnal_cycle_final.png
```

1. **Data Acquisition:** Automated requests to the OpenAQ REST API targeting the Kolkata Central Monitoring Station over a seven-day observation period.

2. **Data Processing:** Time-series alignment, missing-value handling, 24-hour rolling mean calculation, and hourly diurnal aggregation using **Pandas** and **NumPy**.

3. **Visualization:** **Matplotlib** and **Seaborn** plotting routines generating publication-quality figures.

---

## 3. Repository Structure

```text
.
├── fetch_data.py                   # OpenAQ API data extraction script
├── chart1.py                       # 7-day trend & 24-hour rolling average generator
├── chart2.py                       # Diurnal cycle decomposition chart generator
├── kolkata_7day_trend.png          # Generated figure: 7-day timeline + rolling average
├── kolkata_diurnal_cycle_final.png # Generated figure: 24-hour diurnal cycle
├── data/
│   └── kolkata_pm25_data.csv       # Processed 168-hour PM2.5 dataset
└── README.md                       # Project documentation
```

---

## 4. Execution & Reproducibility

### Environment Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib seaborn requests
```

### API Configuration

Before running `fetch_data.py`, replace the placeholder API key with your OpenAQ credentials:

```python
API_KEY = "YOUR_OPENAQ_API_KEY_HERE"
```

### Running the Data Pipeline

```bash
# 1. Extract dataset from the OpenAQ API
python fetch_data.py

# 2. Generate publication figures
python chart1.py
python chart2.py
```

---

## 5. References & Regulatory Standards

- **Central Pollution Control Board (CPCB), Ministry of Environment, Forest and Climate Change (MoEFCC), Government of India**  
  *National Ambient Air Quality Standards (NAAQS)* — 24-hour PM2.5 Limit: **60 µg/m³**

- **World Health Organization (WHO)**  
  *Global Air Quality Guidelines (2021)* — 24-hour PM2.5 Guideline: **15 µg/m³**

- **OpenAQ Platform**  
  Global ambient air quality data aggregator: **https://openaq.org**
