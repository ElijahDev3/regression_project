# Nigeria House Price Prediction 🏠

An end-to-end Machine Learning regression project that predicts residential property prices in Nigeria using property characteristics and location information.

The project combines data preprocessing, regression modelling, and an interactive Gradio web application to make machine learning predictions accessible through a simple user interface.

## 🚀 Live Demo

Try the application here:

https://regression-project-o9qy.onrender.com/

## 📌 Project Overview

Property prices in Nigeria vary significantly depending on location, property type, and physical characteristics.

This project uses historical Nigerian housing data to develop a machine learning application capable of estimating property prices based on user-provided information.

Users can enter details about a property and receive an estimated price through an interactive web interface.

## ✨ Key Features

- Predicts residential property prices.
- Accepts property characteristics as input.
- Considers geographical information, including state and town.
- Uses CatBoost Regression for prediction.
- Provides an interactive Gradio interface.
- Deployed online using Render.
- Accessible through a public web browser.

## 🧠 Machine Learning Approach

The project follows a supervised machine learning regression approach.

The workflow includes:

1. Data loading and exploration.
2. Data cleaning and preprocessing.
3. Handling missing values.
4. Price filtering and preparation.
5. Selection of relevant prediction features.
6. Training a CatBoost regression model.
7. Integrating the model into a Gradio application.
8. Deploying the application online.

### Input Features

The application uses the following property information:

- Number of bedrooms
- Number of bathrooms
- Number of toilets
- Parking spaces
- Property title/type
- Town
- State

### Model

**CatBoost Regressor**

CatBoost was selected for its ability to handle structured datasets, including categorical features.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning utilities |
| CatBoost | Regression modelling |
| Gradio | Interactive web interface |
| Git & GitHub | Version control |
| Render | Cloud deployment |

## 📂 Project Structure

```text
regression_project/
│
├── app.py
├── nigeria_houses_data.csv
├── regression_on_real_estate.ipynb
├── regression_real_estate_project.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/ElijahDev3/regression_project.git
```

### 2. Enter the project directory

```bash
cd regression_project
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
python app.py
```

Open the local Gradio address displayed in your terminal.

## 🌍 Deployment

The application is deployed on Render and is accessible through a public web address.

## 🎯 Project Objectives

- Apply regression techniques to a real-world problem.
- Develop practical machine learning skills.
- Work with structured real estate data.
- Build an interactive machine learning application.
- Gain hands-on experience deploying an ML project to the cloud.

## 🔮 Future Improvements

- Compare additional regression algorithms.
- Improve model performance through hyperparameter tuning.
- Add model evaluation metrics and prediction explanations.
- Expand the dataset with more recent property listings.
- Introduce prediction confidence intervals.
- Improve the application's user experience.

## ⚠️ Disclaimer

Predictions are estimates based on historical data and the features supplied by users. They should not be treated as professional property valuations or the sole basis for real estate investment decisions.

## 👨‍💻 Author

Elijah

Aspiring AI/ML Engineer | Python Developer | Machine Learning Enthusiast
