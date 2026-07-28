# Website/App User Funnel Drop-off Analysis

## About the Project

This project analyzes a website/app user funnel using event-level data. The goal is to find how many users reach each stage of the funnel, calculate the conversion rate between stages, and identify where the highest user drop-off occurs.

## Tools Used

- Python
- Pandas
- Matplotlib
- Git & GitHub

## Dataset

The dataset contains three columns:

- `user_id`
- `step`
- `timestamp`

The funnel stages are:

- Visited Site
- Signup Started
- Details Filled
- Email Verified
- Purchase Completed

## What the Project Does

- Counts unique users at each stage
- Calculates conversion rates
- Calculates drop-off rates
- Finds the stage with the highest drop-off
- Creates a bar chart for the funnel
- Calculates average time between stages
- Compares two user segments
- Saves the results as CSV files

## Project Structure

```
funnel-dropoff-analysis/
│
├── data/
│   └── funnel_events_sample.csv
│
├── output/
│   ├── funnel_analysis_results.csv
│   ├── funnel_chart.png
│   ├── segment_analysis.csv
│   └── time_to_convert.csv
│
├── analysis.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python analysis.py
```

## Output

The program generates:

- Funnel analysis table
- Funnel chart
- Conversion and drop-off rates
- Time-to-convert report
- Segment comparison report

All output files are saved inside the `output` folder.

## Key Result

The biggest drop-off in the funnel is between **Details Filled** and **Email Verified**, with a drop-off rate of **45.83%**.

## Author

Rogith P