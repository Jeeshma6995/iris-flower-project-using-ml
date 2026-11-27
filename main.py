import pandas as p
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error
from sklearn.tree import plot_tree,DecisionTreeRegressor
import matplotlib.pyplot as py
data=p.read_csv("data.csv")
model=DecisionTreeRegressor()
data.columns = ["t1", "t2", "t3", "t4" ,"r"]
encoder=OneHotEncoder()
encoded=encoder.fit_transform(data[['r']]) 
print(encoder.get_feature_names_out())
encoded=p.DataFrame(encoded.toarray(),columns=encoder.get_feature_names_out())
X=data[['t1','t2','t3','t4']]
Y=encoded
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,random_state=42)
model.fit(X_train,Y_train)
result=model.predict(X_test)
print(mean_absolute_error(result,Y_test))
print(model.tree_.feature)
print(model.tree_.threshold)
plot_tree(model)
py.show()