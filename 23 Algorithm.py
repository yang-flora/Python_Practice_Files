# -*- coding: utf-8 -*-
"""
Created on Tue Apr  2 13:27:55 2024

@author: 15368
"""
#Machine Learning Steps

import matplotlib.pyplot as plt

from sklearn import datasets
iris = datasets.load_iris()
print(iris.feature_names)
print(iris.target_names)

X = iris.data #features
y = iris.target #target

#pick two features to use
x1 = X[:,0]
x2 = X[:,1]

#scatter plot
colours = ['red', 'lime', 'blue']
for i in range(len(x1)): 
    plt.scatter(x1[i], x2[i], c= colours[y[i]],label=iris.target_names[y[i]])
    
#make legend work properly on scatter plot
handles, labels = plt.gca().get_legend_handles_labels()
by_label = dict(zip(labels, handles))
plt.legend(by_label.values(), by_label.keys())

#label axis
plt.xlabel(iris.feature_names[1])
plt.ylabel(iris.feature_names[0])
plt.title("Iris Scatter Plot") 

#Divide data into training and test data
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

#create a model
from sklearn.linear_model import SGDClassifier
model = SGDClassifier()

#Train the Model
model.fit(X_train, y_train)
from sklearn import metrics
y_test_pred = model.predict(X_test)
print (metrics.accuracy_score(y_test, y_test_pred))

#Make a prediction
iris_pred = model.predict([[2, 0.1, 0.5, 0.1]])
print(iris_pred)

