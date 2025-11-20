# Google Play Store Apps – Full Data Analysis Report

# Introduction

The Google Play Store is one of the world’s largest platforms for Android applications. Understanding the characteristics of its apps—such as their ratings, installs, reviews, and categories—helps developers, businesses, and analysts make data-driven decisions.

This report analyzes a dataset scraped from the Google Play Store containing 10,000+ apps across multiple categories. The goal is to identify patterns, problems in raw data, insights, and recommendations.


# Project Objective

The objective of this project is to:

•	Analyze app characteristics and trends.

•	Identify most popular app categories.

•	Understand factors influencing installs and ratings.

•	Detect data quality problems.

•	Clean and transform the dataset for accurate insights.

•	Provide business recommendations based on findings.

# Dataset Description

The dataset contains 13 columns, including:

•	App Name
•	Category
•	Rating
•	Reviews
•	Size
•	Installs
•	Type (Free/Paid)
•	Price
•	Content Rating
•	Genres
•	Last Updated
•	Current Version
•	Android Version
Total Rows: 10,841


The dataset includes both numerical and categorical variables.


# Data Problems Identified

The raw dataset contains multiple serious issues:

Missing Values

•	Rating: 1474 missing

•	Size: 1695 missing (“Varies with device”)

•	Current Version: 8 missing

•	Android Version: 2 missing

•	Type: 1 missing

These missing values impact overall analysis and require careful handling.

Incorrect Data Formats

•	Size contains “M”, “k”, and “Varies with device”.

•	Installs contains commas and “+”.

•	Price contains “$”.

•	Reviews column stored as string instead of integer.

Outliers

•	Ratings had a false value of 19.0 (impossible in 1–5 range).

→ Removed row.

Duplicated Records

•	483 duplicate rows found.

→ Removed to avoid skewing results.


# Data Cleaning & Transformation

Converting Formats

•	Size converted to bytes → then MB.

•	Installs cleaned (removed +, commas) → converted to integer.

•	Price cleaned (removed $) → converted to float.


Creating New Features

A new column Installs_category was created using ranges:

•	Very low

•	Low

•	Moderate

•	High

•	Very High

•	Top Notch

Filling Missing Values

•	Missing Ratings filled using mean rating of install category.

•	Size column left as NaN for “Varies with device” (cannot predict size reliably).


# Exploratory Data Analysis

Category Insights

Top Categories by Number of Apps

1.	FAMILY – 1939 apps
2.	GAME – 1121 apps
3.	TOOLS – 841 apps
   
FAMILY and GAME dominate the store.

Categories with Highest Installs

1.	GAME
2.	COMMUNICATION
3.	SOCIAL
   
Categories with Highest Reviews

1.	GAME
2.	COMMUNICATION
3.	SOCIAL
   
Categories with Highest Average Rating

1.	EVENTS
2.	EDUCATION
3.	BOOKS & REFERENCE

# Rating Analysis

•	Most apps rated between 4.0 – 4.5

•	Average rating: 4.19

•	Very few apps rated below 3.

Installs Analysis

Install counts are highly skewed:

•	Most apps are in Low, Moderate, or High install categories.

•	Very few apps reach Top Notch (100M+ installs).

Correlation Insights

Correlation matrix shows:

Feature	Correlation With Installs

Reviews	0.64 (Strong Positive)

Size	0.16 (Weak)

Rating	0.05 (Very Weak)

Price	-0.01 (No relationship)

# Key Insight:

Apps with more reviews tend to have significantly more installs.

Reviews strongly indicate user engagement.

Rating vs Install Category

•	Apps with highest installs have stable, high ratings (around 4.3–4.4).

•	Apps with low installs show more rating variation and missing values.

# Key Insights

 GAME and COMMUNICATION apps dominate total installs and reviews.
 
 Categories like EVENTS and EDUCATION have the highest ratings.
 
 Reviews are the strongest indicator of app popularity.
 
 App size does NOT significantly affect rating or installs.
 
 Most apps are FREE; paid apps form a very small portion.
 
 Data cleaning is essential due to inconsistencies in size, installs, and price.
 

# Business Recommendations

Focus on User Engagement

Encourage users to rate and review apps because:

•	More reviews → more installs.

Target High-Demand Categories

Develop apps in:

•	GAME

•	COMMUNICATION

•	SOCIAL

These categories dominate installs.

Maintain High Ratings (4.2+)

Apps with ratings above 4.2 consistently outperform others.

App Size Optimization Helps—but not critical

Large app size does not significantly impact installs or ratings.

Offer Free Versions

Since most high-install apps are free, pricing affects adoption.

# Limitations
 
•	Dataset includes scraped data — may have inconsistencies.

•	Install values are in ranges (10+, 100+, etc.), not exact numbers.

•	Missing size values (“Varies with device”) cannot be corrected.

•	Some categories are underrepresented.

 # Conclusion

This analysis of Google Play Store apps reveals strong patterns in category popularity, user behavior, and factors influencing app success. The dataset required heavy cleaning due to missing values, incorrect formats, and duplicates.
The strongest indicator of an app’s popularity is the number of user reviews, which directly correlates with installs. High-rated apps (4.0+) dominate the Play Store, indicating overall positive user satisfaction. Categories like GAME and COMMUNICATION remain the most competitive and widely used.
With clean data and structured analysis, this project provides a solid foundation for further machine learning tasks such as rating prediction, app success forecasting, and sentiment analysis.

