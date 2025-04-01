import pickle
import numpy as np
import streamlit as st

# Load the trained model (replace 'your_model.pkl' with your model file)
model = pickle.load(open("trained sonar model.pkl", 'rb'))

# Streamlit app
st.title("Rock or Mine Prediction")

st.markdown(
    """
    This app predicts whether the given input data corresponds to **Rock** or **Mine** based on the trained machine learning model.
    """
)

# Input fields for user data
st.subheader("Enter Input Data:")
input_data = []
for i in range(1, 61):
    value = st.number_input(f"Enter feature {i}:", key=f"feature_{i}")
    input_data.append(value)

# Predict button
if st.button("Predict"):
    # Convert input data to numpy array and reshape
    input_data_as_arr = np.asarray(input_data)
    input_data_as_arr_reshaped = input_data_as_arr.reshape(1, -1)

    # Make prediction
    prediction = model.predict(input_data_as_arr_reshaped)

    # Display the resul
    if prediction[0] == 'R':
        st.success("The data is of **Rock**.")
    else:
        st.success("The data is of **Mine**.")