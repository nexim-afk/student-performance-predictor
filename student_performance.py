import pandas as pd
from sklearn.tree import DecisionTreeClassifier
data = {'StudyHours': [1, 2, 3, 5, 6, 7],
    'Attendance': [50, 60, 65, 80, 85, 90],
    'Result': ['Poor', 'Poor', 'Average', 'Good', 'Good', 'Excellent']}
df = pd.DataFrame(data)
X = df[['StudyHours', 'Attendance']]
y = df['Result']
model = DecisionTreeClassifier()
model.fit(X, y)
study = int(input("Enter study hours: "))
attendance = int(input("Enter attendance percentage: "))
prediction = model.predict([[study, attendance]])
print("Predicted Performance:", prediction[0]) 
