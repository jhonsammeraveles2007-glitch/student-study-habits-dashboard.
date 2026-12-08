# 5–7 Minute Presentation Script
## Student Study Habits and Academic Performance Dashboard

### 1. Introduction
Good day, everyone. Our project is entitled **Student Study Habits and Academic Performance Dashboard**. We developed this interactive dashboard using Python and Streamlit. It explores how study routines and selected lifestyle habits are associated with students' exam scores.

### 2. Dataset and Data Cleaning
Our dataset is called *Student Habits vs Academic Performance* and comes from Kaggle. It contains variables such as daily study hours, sleep hours, social media use, Netflix use, attendance percentage, exercise frequency, and exam score. The dataset is described as simulated student records. Before visualization, we checked the columns and data types, standardized the data, removed exact duplicates, handled missing required values, and checked plausible numerical ranges. The cleaning log shows the actual number of usable records.

### 3. KPI Cards and Filters
At the top, four KPI cards display the total number of students, average exam score, average study time, and average attendance. The sidebar has filters for gender, part-time job, diet quality, and parental education. I will select a filter to demonstrate how the KPI cards and charts update.

### 4. Visualizations
First, the scatter plot compares daily study hours with exam scores. This is appropriate because both variables are numerical. We can observe the direction and spread of the relationship.

Second, the study-time bar chart compares average exam scores across study-hour groups. It helps us compare ordered ranges of study time.

Third, the sleep-duration box plot compares the median and spread of exam scores across sleep groups.

Fourth, the histogram shows the distribution of exam scores and where most scores are concentrated.

Fifth, the correlation heatmap displays relationships among numerical habits and exam score. Values closer to positive one show stronger positive relationships, values closer to negative one show stronger negative relationships, and values near zero show weak linear relationships. Correlation does not prove causation.

Finally, the diet-quality bar chart compares average exam scores across diet categories.

### 5. Findings and Conclusion
Based on our actual dashboard, [state three findings using the displayed values]. Overall, the dashboard allows us to explore how study time and other habits are associated with academic performance. The interactive filters make it easier to compare different groups. Since the dataset is simulated, our findings are limited to this dataset and should not be generalized to every student population. Thank you.
