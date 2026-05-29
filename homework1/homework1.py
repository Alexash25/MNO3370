import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("homework1/employee_dataset_hw1.csv")

# print(df.info())

# ====================================
# Job Satisfaction versus Overtime
# ====================================
# categorical (scale 1 - 5) versus yes/no

# create contingency table
counts = pd.crosstab(
    df["JobSatisfaction"],
    df["OverTime"]
)

percentages = pd.crosstab(
    df["JobSatisfaction"],
    df["OverTime"],
    normalize = "index"
) * 100
percentages.plot(kind="bar", stacked=False)
df["overTimeNum"] = df["OverTime"].map({"No": 0, "Yes": 1})

# print(df["JobSatisfaction"].corr(df["overTimeNum"]))
plt.xlabel("Job Satisfaction")
plt.ylabel("Percentage of Employees Working Overtime")
plt.show()

"""
Report: The stacked percentage bar chart suggests little to no meaningful relationship between job satisfaction and overtime. The proportion 
of employees reporting overtime remains relatively consistent, ranging from 25% to 31%
"""

# ====================================================
# Job Satisfaction versus Attrition
# ====================================================

pd.crosstab(
    df["JobSatisfaction"],
    df["Attrition"],
    normalize="index"
).plot(kind="bar", stacked=False)

plt.show()

# get the correlation
df["AttritionNum"] = df["Attrition"].map({
    "No": 0,
    "Yes": 1
})

print(df["JobSatisfaction"].corr(df["AttritionNum"]))

"""
Report: There exists a weak negative relationship between job satisfaction and attrition (r = -0.103). As job satisfaction increases, 
attrition tends to decrease, although the relationship is relatively weak. This finding is consistent with the organizational behavior 
literature discussed in class, which suggests that employees with higher job satisfaction are less likely to leave the organization. 
The observed relationship in this dataset follows the same direction as the relationship presented in the lecture (r ≈ -0.27), but is 
smaller in magnitude.
"""

# ====================================================
# Monthly Income vs Attrition
# ====================================================
# Are lower-paid employees more likely to leave?

df.boxplot(
    column="MonthlyIncome",
    by="Attrition"
)

plt.show()
print(df.groupby("Attrition")["MonthlyIncome"].mean())
print(df.groupby("Attrition")["MonthlyIncome"].median())
print(df.groupby("Attrition")["MonthlyIncome"].std())

"""
Report: The boxplot suggests a negative relationship between monthly income and attrition. Employees who remained with the organization 
had a higher mean monthly income ($6,832) than employees who left ($4,787). The median monthly income was also higher among employees who 
stayed, indicating that employees with lower incomes were more likely to leave. As discussed in the course material, pay is 
an important facet of job satisfaction. Therefore, this finding is consistent with the idea that lower compensation may contribute to 
employee turnover. However, because this analysis is observational, it demonstrates an association rather than a direct causal 
relationship.
"""