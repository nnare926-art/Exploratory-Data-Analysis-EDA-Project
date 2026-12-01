from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
OUT=ROOT/"outputs"
CHARTS=OUT/"charts"
CHARTS.mkdir(parents=True,exist_ok=True)

df=pd.read_csv(ROOT/"data"/"student_performance.csv")
print("Shape:",df.shape)
print("\nMissing values:\n",df.isnull().sum())
df["Sleep_Hours"]=df["Sleep_Hours"].fillna(df["Sleep_Hours"].median())
df["Attendance_Percent"]=df["Attendance_Percent"].fillna(df["Attendance_Percent"].median())
df["Internet_Access"]=df["Internet_Access"].fillna(df["Internet_Access"].mode()[0])
df=df.drop_duplicates()
numeric=df.select_dtypes(include="number").drop(columns=["Student_ID"],errors="ignore")
numeric.describe().to_csv(OUT/"descriptive_statistics.csv")
corr=numeric.corr()
corr.to_csv(OUT/"correlation_matrix.csv")
corr["Final_Exam_Score"].drop("Final_Exam_Score").sort_values(key=lambda x:x.abs(),ascending=False).to_csv(OUT/"target_correlations.csv")
df.to_csv(OUT/"cleaned_student_performance.csv",index=False)

plt.figure(figsize=(8,5)); plt.hist(df["Final_Exam_Score"],bins=20)
plt.title("Distribution of Final Exam Scores"); plt.xlabel("Score"); plt.ylabel("Students"); plt.tight_layout()
plt.savefig(CHARTS/"score_distribution.png",dpi=150); plt.close()

plt.figure(figsize=(8,5)); plt.scatter(df["Study_Hours_Per_Day"],df["Final_Exam_Score"],alpha=.5)
plt.title("Study Hours vs Final Exam Score"); plt.xlabel("Study Hours per Day"); plt.ylabel("Final Exam Score"); plt.tight_layout()
plt.savefig(CHARTS/"study_vs_score.png",dpi=150); plt.close()

plt.figure(figsize=(8,6)); plt.imshow(corr,aspect="auto"); plt.colorbar(label="Correlation")
plt.xticks(range(len(corr.columns)),corr.columns,rotation=45,ha="right"); plt.yticks(range(len(corr.index)),corr.index)
plt.title("Correlation Heatmap"); plt.tight_layout(); plt.savefig(CHARTS/"correlation_heatmap.png",dpi=150); plt.close()

plt.figure(figsize=(8,5)); plt.scatter(df["Attendance_Percent"],df["Final_Exam_Score"],alpha=.5)
plt.title("Attendance vs Final Exam Score"); plt.xlabel("Attendance (%)"); plt.ylabel("Final Exam Score"); plt.tight_layout()
plt.savefig(CHARTS/"attendance_vs_score.png",dpi=150); plt.close()
print("EDA completed. Check outputs/ for tables and charts.")
