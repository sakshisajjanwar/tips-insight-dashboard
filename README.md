# 🍽️ Restaurant Tips Insights Dashboard

An Interactive Streamlit App for Exploring Tipping Behaviour
This project is a Streamlit-powered interactive dashboard designed to analyze how different factors—such as meal time, day of the week, gender, smoking status, and group size—affect restaurant tipping patterns.
Users can filter, explore, visualize, and interpret key insights from the dataset, all through a clean and intuitive interface.

------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 📘 Project Overview

The Restaurant Tips Insights Dashboard provides:

📊 Interactive data visualizations
🔍 Smart filtering tools for deeper exploration
📈 Statistical summaries of tipping behavior
💡 Insightful patterns on what influences tips

This dashboard is built using Streamlit, with Pandas, Seaborn, and Matplotlib for analytical processing and visualization.

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 📂 Dataset

| **Column Name**    | **Description**                         |
| ------------------ | --------------------------------------- |
| **total_bill**     | Total bill amount                       |
| **tip**            | Tip amount given                        |
| **sex**            | Gender of the payer                     |
| **smoker**         | Indicates whether the payer is a smoker |
| **day**            | Day of the week                         |
| **time**           | Meal time (Lunch / Dinner)              |
| **size**           | Number of people in the dining group    |
| **tip_per_person** | *(Computed)* Tip divided by group size  |

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# 📌 Project Workflow

## 1️⃣ Data Loading

Imported required libraries (Streamlit, Pandas, Seaborn, Matplotlib, PIL)

Loaded the tips dataset using a cached function

Converted categorical columns (sex, smoker, day, time)

Prepared a filtered copy for further analysis

## 2️⃣ Sidebar Filters

Users can filter the dataset interactively by:

Day of the week

Meal time

Smoker / Non-smoker

Gender

The filtered dataset updates all charts, metrics, and tables in real-time.

## 3️⃣ Dashboard Structure

The app contains 4 main sections:

## 🏠 Data Overview

Dataset shape

Raw dataset preview

Basic structure and information

## 📋 Insights

Summary statistics of numeric columns

Summary insights for categorical columns

Highlights of patterns visible in the filtered data

## 📊 Visualizations

Dynamic charts including:

Scatter Plot (choose x, y, hue)

Bar Chart (category frequencies)

Box Plot (distribution of numeric columns)

Histogram (numeric distribution with adjustable bins)

All plots automatically update based on filters.

------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 🧩 Features
### 1. Data Filters

Filter by multiple lifestyle and demographic categories using the sidebar.

### 2. Dataset Overview

See total rows, columns, and a preview of the dataset.

 ### 3. Data Explorer

Generate descriptive statistics and explore data distributions.

 ### 4. Visualizations

Choose from multiple interactive plots:

* Scatter Plot

* Bar Chart

* Box Plot

* Histogram

 ### 5. Tips Analysis

Detailed tip-focused metrics and visual insights.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 🛠️ Technologies Used

| **Category**        | **Tools**                                   |
| ------------------- | ------------------------------------------- |
| **Programming**     | Python                                      |
| **Libraries**       | Streamlit, Pandas, Seaborn, Matplotlib, PIL |
| **IDE**             | VS Code / Jupyter Notebook                  |
| **Version Control** | Git & GitHub                                |

------------------------------------------------------------------------------------------------------------------------------------------------------------------------
```bash
# Step 1 — Clone the Repository
git clone https://github.com/YourUsername/Tips-Insights-Dashboard.git
cd Tips-Insights-Dashboard

# Step 2 — Install Dependencies
pip install -r requirements.txt

# (Optional) Manual Installation
pip install streamlit pandas seaborn matplotlib pill

# Step 3 — Run the Streamlit App
streamlit run tips.py


