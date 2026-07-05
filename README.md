# 📊 AI Job Market Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange?logo=mysql)
![Dash](https://img.shields.io/badge/Dash-Analytics-black?logo=plotly)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-blue?logo=plotly)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-purple?logo=pandas)
![License](https://img.shields.io/badge/License-MIT-green)

An end-to-end data analytics platform built using **Python, MySQL, Dash, and Plotly** to analyze the Indian AI & Data job market.

The platform processes over **97,000 raw job postings**, performs data cleaning and feature engineering, stores the processed data in **MySQL**, and provides interactive dashboards to explore hiring trends, salary insights, and role-specific analytics.

The application is designed to help job seekers understand market demand, salary distributions, hiring locations, required skills, and company hiring patterns through an intuitive interactive dashboard.

## 📑 Table of Contents

- [✨ Features](#-features)
- [🛠️ Tech Stack](#️-tech-stack)
- [📂 Dataset](#-dataset)
- [⚙️ ETL Pipeline](#️-etl-pipeline)
- [🗄️ Database Schema](#️-database-schema)
- [📸 Application Screenshots](#-application-screenshots)
- [📁 Project Structure](#-project-structure)
- [🚀 Installation](#-installation)
- [▶️ Running the Application](#️-running-the-application)
- [💡 Future Improvements](#-future-improvements)
- [👩‍💻 Author](#-author)

## ✨ Features

- 📊 **Interactive Dashboard**
  - Explore key job market metrics including total jobs, companies, cities, and skills.
  - Filter insights by location, experience level, job role, and company.
  - Visualize top hiring roles, top hiring cities, and salary distribution.

- 💰 **Salary Intelligence**
  - Analyze salary trends from **7,577** disclosed salary records.
  - View highest, average, and median salaries.
  - Explore the highest-paying roles and cities.
  - Compare average salary across different experience levels.

- 👨‍💻 **Role Explorer**
  - Analyze a specific job role in detail.
  - View hiring demand, hiring companies, hiring locations, required skills, and experience distribution.
  - Explore salary insights for each role where salary information is available.

- 🗄️ **Data Engineering Pipeline**
  - Processed over **97,000** raw job postings.
  - Cleaned and standardized job titles and locations.
  - Extracted and normalized skills.
  - Performed feature engineering for salary and experience analysis.
  - Stored processed data in a MySQL database for efficient querying.

- 📈 **Interactive Visualizations**
  - Built using Plotly and Dash.
  - Dynamic charts update based on user interactions and filters.

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Database | MySQL, SQLAlchemy |
| Data Visualization | Plotly, Dash |
| Web Framework | Dash, Dash Bootstrap Components |
| Data Analysis | Jupyter Notebook |
| Development Environment | VS Code |
| Version Control | Git, GitHub |

## 📂 Dataset

- **Source:** Public AI & Data job postings dataset
- **Raw Records:** 97,111 job postings
- **Processed Tech Jobs:** 38,078
- **Salary Records:** 7,577 jobs with disclosed salaries

### Key Features

- Job Title
- Company Name
- Location
- Experience
- Salary
- Job Description
- Skills
- Company Rating
- Job Upload Date

## ⚙️ ETL Pipeline

The project follows a complete **ETL (Extract, Transform, Load)** workflow to convert raw job postings into structured datasets for analysis.

```text
Raw Job Dataset (97,111 Records)
            │
            ▼
      Data Cleaning
      • Remove duplicates
      • Handle missing values
      • Standardize text
            │
            ▼
   Feature Engineering
   • Clean job titles
   • Clean locations
   • Experience levels
   • Salary processing
   • Job domain classification
            │
            ▼
     Skills Extraction
     • Normalize skills
     • Create skills table
            │
            ▼
      MySQL Database
      • jobs_clean
      • salary_jobs
      • skills
            │
            ▼
   Interactive Dash Application
```

## 🗄️ Database Schema

The processed data is stored in a MySQL database named **`ai_job_market`**.

### Tables

### `jobs_clean`
Stores cleaned and standardized job postings.

**Key Columns**
- Job Title
- Company Name
- Location
- Experience Level
- Job Domain
- Salary
- Job Description

---

### `salary_jobs`
Contains only jobs with disclosed salary information.

Used for:
- Salary Intelligence Dashboard
- Salary KPIs
- Salary Analysis

---

### `skills`
Stores normalized skills extracted from job descriptions.

Used for:
- Role Explorer
- Skills Analysis
- Hiring Demand Insights

## 📸 Application Screenshots

### 📊 Dashboard

![Dashboard](app/assets/screenshots/dashboard.png)

---

### 💰 Salary Intelligence

![Salary Intelligence](app/assets/screenshots/salary.png)

---

### 👨‍💻 Role Explorer

![Role Explorer](app/assets/screenshots/role_explorer.png)

## 📁 Project Structure

```text
job_market_intelligence/
│
├── app.py
├── database.py
├── utils.py
├── requirements.txt
│
├── archive/
│   ├── salary_app.py
│   └── role_explorer_app.py
│
├── components/
│   ├── cards.py
│   ├── charts.py
│   ├── filter_bar.py
│   └── sidebar.py
│
├── pages/
│   ├── dashboard.py
│   ├── salary.py
│   └── role_explorer.py
│
└── notebooks/
```

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/job_market_intelligence.git
```

### 2. Navigate to the project

```bash
cd job_market_intelligence
```

### 3. Create a virtual environment (optional)

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

Configure your MySQL credentials in `database.py`, then run:

```bash
python app.py
```

The application will be available at:

```text
http://127.0.0.1:8050/
```

## 💡 Future Improvements

- AI-powered resume analyzer
- Personalized career recommendations
- Company insights dashboard
- Skill gap analysis
- Live job scraping
- Salary prediction model
- Cloud deployment

## 🌐 Live Demo

🚧 Coming Soon (Deployment in Progress)

## 🚀 Project Highlights

- 📄 Processed **97,111** raw job postings
- 🧹 Cleaned and standardized **38,078** AI & Data jobs
- 💰 Analyzed **7,577** salary-disclosed jobs
- 🗄️ Designed a **MySQL** database with normalized tables
- 📊 Built an interactive analytics dashboard using **Dash & Plotly**
- 🔍 Implemented role-based insights with dynamic filtering

## 👩‍💻 Author

**Soumya Patil**

B.Tech in Artificial Intelligence & Data Science

If you found this project interesting, feel free to connect and share your feedback.

## 📄 License

This project is intended for educational and portfolio purposes.