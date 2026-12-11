"""Build a machine learning classification model in Python (K-nearest neighbors, scikit-learn).
Will a store customer buy? Inputs: age and salary. Output: purchased (1 = yes, 0 = no).
Run:  pip install numpy pandas scikit-learn   then   python ml_pipeline.py"""
import pickle

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

# 1. Load the data: 40 customers
training_data = pd.read_csv("storepurchasedata.csv")
print(training_data.describe())

X = training_data.iloc[:, :-1].values   # age, salary
y = training_data.iloc[:, -1].values    # purchased

# 2. Split 80/20: 32 customers to train on, 8 kept aside for testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=0)

# 3. Scale: fit on the training data only, then apply the same scaler to the test data
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# 4. Train a KNN classifier: 5 neighbors, Euclidean distance (minkowski with p = 2)
classifier = KNeighborsClassifier(n_neighbors=5, metric="minkowski", p=2)
classifier.fit(X_train, y_train)

# 5. Evaluate on the 8 unseen customers
y_pred = classifier.predict(X_test)
y_prob = classifier.predict_proba(X_test)[:, 1]
print("predicted:", y_pred, "actual:", y_test, "P(buy):", y_prob)
print(confusion_matrix(y_test, y_pred))
print("accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# 6. Predict for new customers: same scaler, then the classifier
for age, salary in [(40, 20000), (42, 50000)]:
    new = sc.transform(np.array([[age, salary]]))
    print(f"age {age}, salary {salary}: buys = {classifier.predict(new)[0]}, "
          f"P(buy) = {classifier.predict_proba(new)[:, 1][0]}")

# 7. Save the classifier and the scaler: they must always travel together
with open("classifier.pickle", "wb") as f:
    pickle.dump(classifier, f)
with open("sc.pickle", "wb") as f:
    pickle.dump(sc, f)
print("saved classifier.pickle and sc.pickle")
