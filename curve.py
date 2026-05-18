import math
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

angle = []
Range = []

# Training data only till 85
for i in range(0,86):

    a = math.radians(i)

    r = (20**2 * math.sin(2*a))/10

    angle.append(i)
    Range.append(r)

x = np.array(angle).reshape(-1,1)
y = np.array(Range)

# Polynomial features
poly = PolynomialFeatures(degree=4)

x_poly = poly.fit_transform(x)

# Train model
model = LinearRegression()

model.fit(x_poly, y)

# Predict 90 degree
test = np.array([[90]])

test_poly = poly.transform(test)

prediction_90 = model.predict(test_poly)

print("Predicted value at 90° =", prediction_90)