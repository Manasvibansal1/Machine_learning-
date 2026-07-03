import streamlit as st
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

# Page Title
st.title("Iris Flower Classification App")

# Cache the dataset
@st.cache_data
def load_data():
    iris = load_iris()

    df = pd.DataFrame(
        iris.data,
        columns=iris.feature_names
    )

    df["species"] = iris.target

    return df, iris.target_names

# Load data
df, target_names = load_data()

# Display dataset
st.subheader("Iris Dataset")
st.write(df.head())

# Train Model
model = RandomForestClassifier(random_state=42)

X = df.iloc[:, :-1]
y = df.iloc[:, -1]

model.fit(X, y)

st.sidebar.header("Input Features")

# Sliders
sepal_length = st.sidebar.slider(
    "Sepal Length (cm)",
    float(df.iloc[:, 0].min()),
    float(df.iloc[:, 0].max()),
    float(df.iloc[:, 0].mean())
)

sepal_width = st.sidebar.slider(
    "Sepal Width (cm)",
    float(df.iloc[:, 1].min()),
    float(df.iloc[:, 1].max()),
    float(df.iloc[:, 1].mean())
)

petal_length = st.sidebar.slider(
    "Petal Length (cm)",
    float(df.iloc[:, 2].min()),
    float(df.iloc[:, 2].max()),
    float(df.iloc[:, 2].mean())
)

petal_width = st.sidebar.slider(
    "Petal Width (cm)",
    float(df.iloc[:, 3].min()),
    float(df.iloc[:, 3].max()),
    float(df.iloc[:, 3].mean())
)

# User Input
input_data = [[
    sepal_length,
    sepal_width,
    petal_length,
    petal_width
]]

# Prediction
prediction = model.predict(input_data)
prediction_proba = model.predict_proba(input_data)

# Output
st.subheader("Prediction")

st.success(
    f"Predicted Species: {target_names[prediction[0]]}"
)

st.subheader("Prediction Probabilities")

prob_df = pd.DataFrame(
    prediction_proba,
    columns=target_names
)

st.write(prob_df)

# Show selected values
st.subheader("Selected Features")

input_df = pd.DataFrame(
    input_data,
    columns=[
        "Sepal Length",
        "Sepal Width",
        "Petal Length",
        "Petal Width"
    ]
)

st.write(input_df)