"""Train the small model in Python with scikit-learn, then export what it learned to model.json for the browser.
The model is KNN (k=5) on Age + Salary with a StandardScaler: what a KNN model "learns" is the scaler's mean and
scale plus the scaled training points, so those are the numbers that go into the JSON file."""
import json

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

data = pd.read_csv("storepurchasedata.csv")
X = data.iloc[:, :-1].values
y = data.iloc[:, -1].values
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=0)

sc = StandardScaler()
X_train_s = sc.fit_transform(X_train)
classifier = KNeighborsClassifier(n_neighbors=5)
classifier.fit(X_train_s, y_train)
for age, salary in ((40, 20000), (42, 50000)):
    p = classifier.predict_proba(sc.transform([[age, salary]]))[0, 1]
    print(f"Python says: age {age}, salary {salary} -> probability of buying {p}")

model = {"k": 5, "mean": sc.mean_.tolist(), "scale": sc.scale_.tolist(),
         "points": X_train_s.round(6).tolist(), "labels": y_train.tolist()}
json.dump(model, open("model.json", "w"))
print("wrote model.json")
