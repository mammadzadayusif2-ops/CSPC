import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df=pd.read_csv("data/concrete.csv")


#A2
print("Duplicates:")
print(df.duplicated().sum())
print("Missing values:")
print(df.isna().sum())
df=df.drop_duplicates().reset_index(drop=True)
print(df.describe())
X=df.drop(columns=["strength"])
y=df["strength"]

plt.figure()
plt.scatter(df["cement"],df["strength"])
plt.xlabel("Cement")
plt.ylabel("Strength")
plt.title("Strength vs Cement")
plt.savefig("Str_Cem.png")

plt.figure()
plt.scatter(df["age"],df["strength"])
plt.xlabel("Age")
plt.ylabel("Strength")
plt.title("Strength vs Age")
plt.savefig("Str_Age.png")


#A3
from sklearn.model_selection import train_test_split
X_train,X_test,y_train,y_test=train_test_split(X,y,train_size=0.8,random_state=42)

print("Size of training data:",len(X_train))
print("Size of test data:",len(X_test))

#A4
from sklearn.linear_model import LinearRegression
from sklearn.metrics import root_mean_squared_error,mean_absolute_error,r2_score,mean_squared_error

model= LinearRegression()
model.fit(X_train,y_train)

y_train_pred=model.predict(X_train)
y_test_pred=model.predict(X_test)

y_train_rmse=root_mean_squared_error(y_train_pred,y_train)  
y_test_mae=root_mean_squared_error(y_test_pred,y_test)
y_test_mae=mean_absolute_error(y_test_pred,y_test)

train_r2=r2_score(y_train,y_train_pred)
test_r2=r2_score(y_test,y_test_pred)

n=len(X_train)
p=X_train.shape[1]

train_adj_r2 = 1 - (1 - train_r2) * (n - 1) / (n - p - 1)

table=pd.DataFrame({"train": [y_train_rmse,np.nan,train_r2,train_adj_r2],
                    "test": [y_train_rmse,y_test_mae,test_r2,np.nan]},index=["RMSE","MAE","R2","ADJR2"])

print("\n",table)

print("Weights:",model.coef_)
print("Bias:",model.intercept_)

res=y_test-y_test_pred
plt.figure()
plt.scatter(X_test["age"],res)
plt.axhline(y=0,linestyle="--")
plt.xscale("log")
plt.xlabel("Age")
plt.ylabel("Residual")
plt.title("Residual vs Age")
plt.savefig("Residual_age.png")





"""A5"""
from sklearn.preprocessing import PolynomialFeatures,StandardScaler
from sklearn.pipeline import make_pipeline

poly=make_pipeline(PolynomialFeatures(degree=2,include_bias=False),
                   StandardScaler(),
                   LinearRegression())

poly.fit(X_train,y_train)
p=poly[0].n_output_features_

results=[]
for i in [1,2,3,4]:
    poly= make_pipeline(PolynomialFeatures(degree=i,include_bias=False),
                   StandardScaler(),
                   LinearRegression())

    poly.fit(X_train,y_train)

    trainpred=poly.predict(X_train)
    testpred=poly.predict(X_test)

    p=poly[0].n_output_features_
    n=len(X_train)

    train_rmse=np.sqrt(mean_squared_error(y_train,trainpred))
    test_rmse=np.sqrt(mean_squared_error(y_test,testpred))

    train_r2=r2_score(y_train, trainpred)
    test_r2=r2_score(y_test, testpred)

    train_adj_r2 = 1 - (1 - train_r2) * (n - 1) / (n - p - 1)

    results.append([
        i,p,train_rmse,test_rmse,
        train_r2,train_adj_r2,test_r2
    ])


results = pd.DataFrame(results, columns=[
    "Degree", "Features", "Train RMSE", "Test RMSE",
    "Train R2", "Train Adjusted R2", "Test R2"
])

print(results)

"""A6"""


y_class=(df["strength"]>=40).astype(int)
Xc_train, Xc_test, c_train, c_test = train_test_split(
X, y_class, test_size=0.2, random_state=42, stratify=y_class)



from sklearn.neighbors import KNeighborsClassifier

knn_result=[]
for k in [1, 3, 5, 7, 15, 25, 51, 101]:
    knn=make_pipeline(StandardScaler(),
                      KNeighborsClassifier(n_neighbors=k,weights="uniform",metric="minkowski",p=2))
    knn2=KNeighborsClassifier(n_neighbors=k,weights="uniform",metric="minkowski",p=2)

    knn.fit(Xc_train,c_train)
    knn2.fit(Xc_train,c_train)
    

    trainscore=knn.score(Xc_train,c_train)
    testscore=knn.score(Xc_test,c_test)

    stscore=knn2.score(Xc_test,c_test)

    knn_result.append([k,trainscore,testscore,stscore])

knn_result=pd.DataFrame(knn_result,columns=["K","Train","Test","Test Unscaled"])
print(knn_result)