"""Train the small model used in the video: KNN, k=5, on Age + Salary, with a StandardScaler.
Writes classifier.pickle and sc.pickle next to this file."""
import pickle

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

data = pd.read_csv("storepurchasedata.csv")
X = data.iloc[:, :-1].values
y = data.iloc[:, -1].values
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=0)

sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

classifier = KNeighborsClassifier(n_neighbors=5, metric="minkowski", p=2)
classifier.fit(X_train, y_train)
print("test accuracy:", classifier.score(X_test, y_test))

pickle.dump(classifier, open("classifier.pickle", "wb"))
pickle.dump(sc, open("sc.pickle", "wb"))
print("saved classifier.pickle and sc.pickle")
