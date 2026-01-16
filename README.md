# CS2 Market Analytics Pipeline

## Project Overview
This project is a complete data analytics pipeline built to monitor and analyze pricing behavior within the Counter Strike 2 virtual market. The goal of the project is to transform raw market data into clear and useful insights through visualization.

The system uses a Python script to automatically collect live price and trading volume data from the Steam Community Market API. The collected data is then cleaned, organized, and visualized using Microsoft Power BI to highlight market trends and differences in trading activity between asset categories.

## How the Project Works
The process begins with a Python script that sends requests to the Steam Community Market API. To ensure stable data collection, the script includes time delays between requests in order to avoid rate limiting issues. The script retrieves live price and volume data for more than forty different market items.

After the data is collected, it is exported into a CSV file. This file is then imported into Power BI, where Power Query is used to clean the data. Common transformations include removing currency symbols, correcting data types, and handling missing values. Once the data is prepared, it is used to build an interactive dashboard.

## Dashboard Description
The Power BI dashboard is designed to help analyze market activity in a simple and intuitive way. Users can filter items by category such as cases or weapons and compare trading volumes across different assets. Visual elements such as bar charts are used to make trends and differences easy to understand.

## Technologies Used
Python was used to automate data collection from the Steam Community Market API. Microsoft Power BI was used for data cleaning, modeling, and visualization. The dataset was generated from real time market data.

## How to Run the Project
First, make sure Python is installed on your machine. After that, run the data collection script to generate the dataset.

```bash
python market_scraper.py
