# Rock vs Mine Prediction

## Problem, solution & my contribution

### Problem
The sonar dataset represents each observation as 60 numerical measurements. Interpreting a row of feature values directly does not provide a convenient way for a user to obtain a rock-versus-mine classification.

### Solution
I built a machine-learning classification workflow and wrapped the saved model in a Streamlit interface so a user can submit the feature values and receive a predicted class.

### What I implemented
- Worked with the sonar dataset in a Jupyter notebook for model exploration/training.
- Used the trained classifier saved in a Pickle artifact for inference.
- Built a Streamlit form with 60 numerical input fields.
- Connected the submitted values to the model and displayed the predicted Rock or Mine label.

### Engineering considerations
The interface expects the full 60-feature input in the model's expected order. The model is an educational demonstration and is not validated for operational naval or safety decisions. Input validation, model evaluation reporting, and explainability would be useful next steps.

### Value demonstrated
This project demonstrates an end-to-end introductory ML workflow, from a tabular dataset and trained model artifact to an interactive prediction interface.


A machine-learning classification project that predicts whether a set of sonar measurements represents a rock or a mine. The repository includes a notebook, the sonar dataset, a serialized trained model, and a Streamlit interface for entering measurements and viewing a prediction.

## How it works

1. The model is trained using the sonar dataset.
2. Each sample contains 60 numerical features.
3. The Streamlit app collects 60 feature values from the user.
4. The saved model predicts a class.
5. The interface displays **Rock** or **Mine**.

## Tech stack

- Python
- NumPy
- scikit-learn (model artifact)
- Streamlit
- Pickle
- Jupyter Notebook

## Repository files

| File | Purpose |
| --- | --- |
| `Sonar_rock.ipynb` | Model exploration/training notebook |
| `sonar data.csv` | Sonar measurements dataset |
| `trained sonar model.pkl` | Serialized trained classifier |
| `web app .py` | Streamlit prediction interface |

## Run locally

Create and activate a virtual environment, then install the required packages:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install numpy streamlit scikit-learn
streamlit run "web app .py"
```

The app expects `trained sonar model.pkl` to be in the working directory.

## Using the app

1. Launch the Streamlit app.
2. Enter the 60 numerical feature values for a sample.
3. Select **Predict**.
4. Read the predicted class shown by the application.

## Important

This is an educational machine-learning demonstration, not a validated naval or safety system. Predictions depend on the model and input data quality. The app currently uses a fixed set of 60 input fields and does not provide probability calibration or model-explanation output.
