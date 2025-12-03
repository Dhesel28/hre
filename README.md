# Summer to Fall Transition & Fall Opening Dashboard

An interactive dashboard for analyzing the Summer to Fall Transition and Fall Opening Process Improvement Survey data for Vanderbilt University Housing & Residential Education.

## Features

- **Executive Summary**: Key metrics and overall satisfaction distribution
- **Detailed Analysis**: Category-by-category satisfaction heatmap
- **Process Categories**: Breakdown by major process areas (Key Management, Room Inspections, etc.)
- **Feedback & Comments**: All open-ended responses and suggestions
- **Vanderbilt Branding**: Full integration of Vanderbilt University's gold and black theme colors

## Installation

1. Ensure you have Python 3.7+ installed
2. Install required packages:

```bash
pip install -r requirements.txt
```

## Running the Dashboard

To launch the dashboard, run:

```bash
streamlit run dashboard.py
```

The dashboard will open automatically in your default web browser at `http://localhost:8501`

## Dashboard Views

### 📊 Overview
- **Average Satisfaction Score**: Overall average rating (1-5 scale)
- **Total Responses**: Number of survey respondents
- **Satisfaction Rate**: Percentage of satisfied/very satisfied responses
- **Overall Distribution**: Bar chart showing distribution of all ratings
- **Efficiency & Effectiveness**: Grouped comparison of process efficiency

### 🔍 Detailed Analysis
- **Satisfaction by Category**: Horizontal bar chart ranking all process categories
- **Top Challenging Areas**: Most frequently mentioned challenges
- **Top Effective Areas**: Most frequently mentioned effective processes

### 📈 Trends & Insights (NEW!)
Advanced analytics section featuring:
- **Priority Matrix**: Strategic quadrant analysis (Maintain, Monitor, Improve, Priority Action)
- **Top Priority Areas**: Data table of lowest-scoring processes
- **Process Correlation Heatmap**: Identifies interdependent processes
- **Sentiment Analysis**: Automated sentiment scoring of all feedback
  - Positive/Neutral/Negative classification
  - Sentiment breakdown by category
- **Key Themes Extraction**: TF-IDF analysis identifying recurring themes
- **Word Cloud Visualizations**: Visual representation of most common terms
  - Challenging areas word cloud
  - Improvement suggestions word cloud

### 📋 Process Categories
Detailed breakdowns for:
- Key Management processes
- Room Inspections
- Housing Assignments
- Staffing
- Timeline & Communications
- Other Processes

### 💬 Feedback & Comments (ENHANCED!)
Open-ended responses with sentiment indicators:
- Suggested improvements (with 🟢 Positive / ⚪ Neutral / 🔴 Negative labels)
- Additional comments
- Unnecessary/redundant steps

## Color Scheme

The dashboard uses Vanderbilt University's official colors:
- **Gold**: #CFAE70 (primary)
- **Gold Dark**: #866D4B (accents)
- **Gold Light**: #F0E6D2 (backgrounds)
- **Black**: #000000 (text and headers)

## Data File

The dashboard reads from:
```
Summer to Fall Transition & Fall Opening - Process Improvement Survey(1-12).xlsx
```

Ensure this file is in the same directory as `dashboard.py`.

## Technologies Used

- **Streamlit**: Interactive web application framework
- **Plotly**: Interactive visualizations
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **WordCloud**: Word cloud visualizations
- **TextBlob**: Natural language processing and sentiment analysis
- **NLTK**: Text processing toolkit
- **Scikit-learn**: Machine learning (TF-IDF, correlation analysis)
- **Matplotlib**: Statistical graphics

## Created for

Vanderbilt University
Housing & Residential Education (HRE)
Academic Year 2025-2026
