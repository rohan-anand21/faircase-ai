import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("binsPeopleAllegations.csv")
df = df.select_dtypes(include='number') #the names will mess up clustering
from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import QuantileTransformer

scaler = MinMaxScaler()
scaled_df = scaler.fit_transform(df)
scaled_df = pd.DataFrame(scaled_df, columns=df.columns)

#BELOW TESTS FOR BEST CLUSTER USING ELBOW METHOD AND INERTIA
inertia = []
for k in range(1, 11):
    kmeans = KMeans(n_clusters=k)
    kmeans.fit(scaled_df)
    inertia.append(kmeans.inertia_)

plt.figure(figsize=(10, 6))
plt.plot(range(1, 11), inertia, marker='o')
plt.xlabel('Number of Clusters')
plt.ylabel('Inertia')
plt.title('Inertia with Different # of Clusters [MinMax Scaler]')
plt.show()
