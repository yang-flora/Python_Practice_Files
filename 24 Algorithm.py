# -*- coding: utf-8 -*-
"""
Created on Thu Apr  4 13:06:28 2024

@author: 15368
"""

from sklearn import datasets
digits = datasets.load_digits()

import matplotlib.pyplot as plt
_, axes = plt.subplots(1, 4)
images_and_labels = list(zip(digits.images, digits.target))
for ax, (image, label) in zip(axes, images_and_labels[:4]): 
    ax.imshow(image, cmap=plt.cm.gray_r, interpolation='nearest') 
    ax.set_title('Training: %i' % label)   
    
X = digits.data
y = digits.target
print(X[0])
print(y[0])

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

from sklearn.svm import SVC
model = SVC()

model.fit(X_train, y_train)

from sklearn import metrics
y_test_pred = model.predict(X_test)
print(metrics.accuracy_score(y_test, y_test_pred))

disp = metrics.plot_confusion_matrix(model, X_test, y_test)



# from sklearn.cluster import KMeans
# from sklearn import datasets
# from sklearn.preprocessing import scale
# from sklearn.decomposition import PCA
# import matplotlib.pyplot as plt

# iris = datasets.load_iris()
# X = iris.data
# data = scale(X)

# reduced_data = PCA(n_components=2).fit_transform(data)
# kmeans = KMeans(init='k-means++', n_clusters=4, n_init=3)
# kmeans.fit(reduced_data)

# plt.plot(reduced_data[:, 0], reduced_data[:, 1], 'k.', markersize=2)
# centroids = kmeans.cluster_centers_
# plt.scatter(centroids[:, 0], centroids[:, 1],marker='x', s=169, linewidths=3,color='r', zorder=10)