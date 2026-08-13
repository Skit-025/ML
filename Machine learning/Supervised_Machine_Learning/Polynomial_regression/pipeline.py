import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from  sklearn.model_selection import train_test_split as tts
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import Pipeline

# Define x and y
x=0.6*np.random.rand(100,1)-3
y=0.5*(x**2)+1.5*x+2+np.random.rand(100,1)

# do train_test_split
x_train,x_test,y_train,y_test=tts(
    x,y,
    test_size=0.2,
    random_state=32
)



# Before feeding the data to the model lets first transform it into polynomial features and implement the pipeline
def poly_regression(deg):
    new_x=np.linspace(-3,3,200).reshape(200,1)

    # Initialize the model
    model=LinearRegression(n_jobs=-1)
    poly=PolynomialFeatures(degree=deg,include_bias=True)
    poly_regression=Pipeline([('poly',poly),('model',model)])
    poly_regression.fit(x_train,y_train)
    y_pred_new=poly_regression.predict(new_x)

    plt.figure(figsize=(9,7))
    plt.plot(new_x, y_pred_new, "r", linewidth=2, label="Degree"+str(deg))
    plt.plot(x_train, y_train, "b.", label="Training points")
    plt.plot(x_test, y_test, "g.", label="Testing points")

    plt.legend(loc='upper left')
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Quadratic Relationship with Noise")
    plt.axis([-4,4,0,10])
    plt.show()

poly_regression(2)
# Feed the data to the model
