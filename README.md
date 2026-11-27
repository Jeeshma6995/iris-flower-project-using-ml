# Iris Flower Prediction Using Decision Tree

## Overview
This project uses the Iris flower dataset to explore how flower measurements can be used to predict the flower species. A Decision Tree Regressor is trained using four input features, and the target species is transformed using One-Hot Encoding.

The project focuses on understanding the machine learning workflow, including data preparation, encoding categorical variables, model training, prediction, evaluation, and decision tree visualization.

## Dataset
The Iris dataset contains measurements of three different species of iris flowers.

The four input features used in this project are:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

The target variable is the flower species:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Matplotlib

## Project Workflow

1. **Data Loading** – Load the dataset using Pandas.
2. **Column Renaming** – Assign names to the four input features and target variable.
3. **Target Encoding** – Use OneHotEncoder to transform the categorical species labels into numerical representations.
4. **Feature and Target Separation** – Separate the input features (X) from the encoded target (Y).
5. **Train-Test Split** – Split the data into training and testing sets using `train_test_split`.
6. **Model Training** – Train a Decision Tree Regressor on the training data.
7. **Prediction** – Predict the encoded target values for the test data.
8. **Evaluation** – Evaluate predictions using Mean Absolute Error (MAE).
9. **Tree Visualization** – Visualize the trained decision tree using Matplotlib and Scikit-learn.

## Model Details

- **Algorithm:** Decision Tree Regressor
- **Target Transformation:** One-Hot Encoding
- **Evaluation Metric:** Mean Absolute Error (MAE)
- **Split:** Training and testing data
- **Random State:** 42

The decision tree learns patterns from the flower measurements and uses them to predict the encoded species representation.

## Visualization

The project visualizes the trained decision tree, allowing the branching structure, feature selection, and decision thresholds to be examined.

It also prints:
- Feature indices used by the tree
- Decision thresholds at each node

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/iris-flower-prediction.git
```

### 2. Navigate to the project directory

```bash
cd iris-flower-project-using-ml
```

### 3. Install dependencies

```bash
pip install pandas scikit-learn matplotlib
```

### 4. Run the Python file

```bash
python main.py
```

## What I Learned

- Preparing datasets for machine learning
- Encoding categorical target variables using OneHotEncoder
- Splitting datasets into training and testing sets
- Training and using a Decision Tree model
- Evaluating predictions using Mean Absolute Error
- Understanding decision tree features and thresholds
- Visualizing machine learning models

## Future Improvements

- Compare Decision Tree performance with other ML algorithms.
- Explore the dataset using exploratory data analysis (EDA).
- Experiment with different tree depths and hyperparameters.
- Improve evaluation using classification-specific metrics.
- Implement a classification-based approach for predicting flower species.
