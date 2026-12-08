# Student Study Habits and Academic Performance Dashboard
## Written Descriptive Discussion Template

**Important:** Replace every bracketed item with the values from your actual running dashboard. Confirm the actual CSV row count and cleaning log. Do not submit invented results.

### A. Dataset Overview and Data Cleaning
Our project, titled **Student Study Habits and Academic Performance Dashboard**, uses the Kaggle dataset *Student Habits vs Academic Performance* by Jayaant Anaath: https://www.kaggle.com/datasets/jayaantanaath/student-habits-vs-academic-performance. Public descriptions identify 1,000 student records and 16 variables. The dataset includes study time, sleep, social media use, Netflix use, attendance, exercise frequency, mental-health rating, demographic and lifestyle categories, and exam score. The dataset is described as simulated student data.

We used Python Pandas to inspect and prepare the data. We standardized column names, trimmed spaces in categorical fields, converted numerical measurements to numeric types, removed exact duplicate rows, excluded rows missing required analysis fields, and checked values against plausible ranges. The dashboard's cleaning log reports the actual number of rows removed and retained. We did not automatically remove every unusual value; outliers should be investigated in context.

### B. Guiding Questions and KPI Summary
The dashboard answers four questions:
1. How is daily study time associated with students' exam scores?
2. How are sleep duration and screen time related to academic performance?
3. Do average exam scores differ across student lifestyle or demographic groups?
4. Which numerical habits and academic measures have the strongest correlations?

The KPI cards report [total students], [average exam score]/100, [average daily study hours], and [average attendance percentage]. These provide a quick summary of the selected student records. The values change when dashboard filters are applied.

### C. Visual-by-Visual Descriptive Walkthrough
**Chart 1 — Study Hours and Exam Scores.** This scatter plot places daily study hours on the horizontal axis and exam score on the vertical axis. A scatter plot is appropriate because both variables are numerical. The points show [describe the observed pattern], while the trendline indicates [describe positive, negative, or weak direction]. A trend does not prove that study hours alone cause the score differences.

**Chart 2 — Average Exam Score by Study-Time Group.** This bar chart compares average exam scores across ordered daily study-hour ranges. The chart helps show whether average scores differ between students in different study-time groups. The group with the highest average is [group] at [value]/100, while [group] has the lowest at [value]/100.

**Chart 3 — Exam Score by Sleep Duration.** This box plot compares score distributions across sleep-duration groups. It shows the median, spread, and possible outliers in each group. The results indicate [describe actual medians and spread].

**Chart 4 — Exam Score Distribution.** The histogram shows how frequently different exam scores occur. The distribution is [describe shape and concentration], with most observations around [range]. The box plot provides an additional summary of the median and spread.

**Chart 5 — Numerical Correlation Heatmap.** The heatmap includes numerical habits and exam score only. Pearson correlation coefficients range from -1 to +1. Values near +1 indicate strong positive linear relationships; values near -1 indicate strong negative linear relationships; values near 0 indicate weak linear relationships. The numerical variable with the strongest correlation magnitude with exam score is [variable], with r = [value]. Correlation does not imply causation.

**Chart 6 — Average Exam Score by Diet Quality.** This bar chart compares average exam scores across diet-quality categories. A bar chart is suitable for comparing a numerical average across categorical groups. The observed pattern is [describe actual result].

### D. Correlation Heatmap Interpretation
The heatmap shows that [variable] has a [positive/negative/weak] relationship with exam score (r = [value]). The relationship between [variable 1] and [variable 2] is [direction and strength] (r = [value]). These coefficients describe linear associations in this dataset; they do not establish cause and effect.

### E. Key Takeaways and Practical Implications
Based on the actual dashboard:
1. [Finding supported by the study-hours comparison or scatter plot.]
2. [Finding supported by sleep, screen-time, or attendance results.]
3. [Finding supported by the correlation heatmap or diet comparison.]

These observations may help students and educators discuss study routines, sleep, screen time, attendance, and other lifestyle factors. Since the dataset is simulated, the results should be treated as an educational analysis example and should not automatically be generalized to all students.

### Kaggle Source
Jayaant Anaath. *Student Habits vs Academic Performance*. Kaggle.  
https://www.kaggle.com/datasets/jayaantanaath/student-habits-vs-academic-performance
