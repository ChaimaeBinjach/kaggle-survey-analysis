# 📝 Kaggle Survey Insights (2017–2021)

Dataset: [Kaggle Data Science Survey (2017–2021)](https://www.kaggle.com/datasets/andradaolteanu/kaggle-data-science-survey-20172021)

---

## 📊 Project Overview

The Kaggle Survey is a large dataset collected between **2017 and 2021**, where thousands of data scientists and machine learning practitioners shared information about their background, tools, careers, and demographics.  

It contains **293 columns** with a wide range of information:  
- Which programming languages people use  
- What job titles they have  
- Salary ranges  
- Gender distribution  
- Education and career background  

Because the dataset is so big and messy, we wanted to **make it simple, clean it up, and extract the most important insights** that tell a story about the data science community.

---

## 🛠️ Tools & Libraries Used

To work with the dataset, we used:
- **Python** (main programming language)  
- **Pandas** (for working with data tables)  
- **NumPy** (for calculations)  
- **Matplotlib** (for charts and visualizations)  
- **Regex (re)** (for cleaning and transforming messy text and salary ranges)

---

## ⚙️ How We Solved the Problem

When approaching the dataset, we broke down the work into **clear steps**. Here’s the thought process:

1. **Understand the Data**  
   - First, we loaded the CSV file and printed basic information about it: number of rows, number of columns, memory usage.  
   - This showed us how *big* and *messy* the dataset is (almost 300 columns).  

2. **Clean the Data**  
   - Removed duplicates (same person filling survey twice).  
   - Dropped rows that had no useful information.  
   - Standardized values — for example, gender had many different ways of being written (“Male”, “male ”, “Man”), so we cleaned them into consistent categories:  
     - Male  
     - Female  
     - Non-binary  
     - Prefer Not To Say  
     - Prefer To Self-Describe  

   This step made the dataset easier to analyze without confusion.  

3. **Extract Insights**  
   We decided to focus on the **most universal and interesting questions** from the survey:  
   - **Gender distribution** → Who is filling the survey?  
   - **Job roles** → What are the most common roles in data science?  
   - **Programming languages** → Which tools are people using the most?  
   - **Salaries** → If available, what do income ranges look like?  

   For each, we wrote Python functions that:  
   - Counted the most common categories  
   - Converted messy text into clean values  
   - Summarized the data in percentages and counts  

4. **Visualize the Results**  
   To make the insights easier to understand, we created a **dashboard image (`summary_dashboard.png`)** that combines everything in one place:  
   - A bar chart for gender distribution  
   - A bar chart for top job roles  
   - A histogram for salary distribution  

   If no salary data is available, the dashboard clearly states:  
   `No salary data available`.  

---

## 📊 Example Insights from the Dataset

When we ran the project on the Kaggle Survey data, here’s what we discovered:  

- **Most common gender:** Male  
- **Gender distribution:**  
  - Male: 80.47%  
  - Female: 17.77%  
  - Non-binary: 0.14%  
  - Prefer Not To Say: 1.62%  

- **Top job roles:**  
  - Student  
  - Data Scientist  
  - Software Engineer  
  - Data Analyst  
  - Other  

- **Most popular programming language:** Python  
- **Average salary:** Not always available, since not every year had salary data  

These results give a clear picture of the Kaggle community during 2017–2021.

---

📊 Making sense of surveys Chaimae ❤️
