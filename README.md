# Data-Driven Job Search Dashboard

## Overview

This project is an end-to-end data analysis and visualization system that processes job listing data and presents insights through an interactive web dashboard.

It demonstrates the full workflow of:

* Data cleaning and preprocessing
* Data analysis and summarization
* Front-end visualization and user interaction

The goal is to help users better understand job market trends such as salary distribution, in-demand skills, and location patterns.

---

## Features

* Upload custom job datasets (CSV format)
* Clean and standardize messy data using Python
* Interactive filtering by:

  * Job title / keyword search
  * Location
  * Role type
  * Salary threshold
* Automatic insights including:

  * Average salary
  * Top skills
  * Top locations
* Dynamic job listing display

---

## Tech Stack

**Data Processing**

* Python
* Pandas

**Frontend**

* HTML
* CSS
* JavaScript

**Visualization**

* Matplotlib (for data analysis stage)
* Custom JS-based charts (dashboard display)

---

## Project Structure

```
project-folder/
│
├── jobs_raw.csv          # Raw dataset (uncleaned)
├── jobs_cleaned.csv      # Cleaned dataset (generated)
├── clean_data.py         # Python data cleaning script
├── index.html            # Dashboard UI
└── README.md             # Project documentation
```

---

## Data Cleaning Pipeline

The Python script performs the following steps:

* Standardizes text fields (title, company, location, role)
* Converts salary values into numeric format
* Cleans and normalizes skill lists
* Removes duplicates
* Handles missing or inconsistent values
* Outputs a structured dataset for visualization

---

## How to Run

### Step 1 — Prepare Data

Place your raw dataset as:

```
jobs_raw.csv
```

---

### Step 2 — Clean Data

Run the Python script:

```
python clean_data.py
```

This will generate:

```
jobs_cleaned.csv
```

---

### Step 3 — Launch Dashboard

Open:

```
index.html
```

Upload `jobs_cleaned.csv` in the dashboard interface.

---

## Example Insights

The dashboard can reveal:

* Most in-demand technical skills (e.g., Python, SQL)
* Salary trends across roles
* Geographic distribution of opportunities
* Differences between Data, Product, and UX roles

---

## Motivation

Job searching often involves scattered data across multiple platforms.
This project simulates a centralized system that aggregates, analyzes, and presents job data in a structured way to support better decision-making.

---

## Future Improvements

* Connect to real APIs (LinkedIn, Indeed scraping)
* Add interactive charts (D3.js or Chart.js)
* Deploy as a live web app
* Add user account and job tracking system

---

## Resume Impact

This project demonstrates:

* End-to-end data workflow (cleaning → analysis → visualization)
* Ability to handle messy real-world datasets
* Front-end development and user-focused design
* Product thinking in building interactive tools

---
