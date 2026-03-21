import numpy as np
from sklearn.linear_model import LogisticRegression

x = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]],)
y = np.array([80, 30, 50, 2, 77, 33, 55, 32332, 122, 1344])

model = LogisticRegression(max_iter=1000)
model.fit(x, y)

num_hours = np.array([[5.5]])
predicted_score = model.predict(num_hours)
print("Predicted class for 5.5 hours of study:", "Pass" if predicted_score == 1 else "Fail")