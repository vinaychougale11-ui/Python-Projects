import requests
import pandas as pd
import matplotlib.pyplot as plt

url = "http://127.0.0.1:5000/students"

response = requests.get(url)
print("API Status:", response.status_code)

data = response.json()

df = pd.DataFrame(data)

print("\nStudent Scores:")
print(df)

average = df["score"].mean()
print("\nAverage Score:", average)

plt.bar(df["name"], df["score"])
plt.xlabel("Student Name")
plt.ylabel("Test Score")
plt.title("Student Test Scores")

plt.savefig("student_chart.png")
print("\nChart saved as student_chart.png")

plt.show()