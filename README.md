**🍽️ Restaurant Profit Predictions System**



**📌 Introduction**

This is a mini project developed using Python. The Restaurant Profit Predictions System is a Machine Learning-based GUI application that helps predict the estimated profit of a restaurant based on its expenses, number of customers, and average order value.
It uses Tkinter for the graphical user interface, Random Forest Regression for profit prediction, and Excel file handling to store restaurant prediction records permanently.


**✨ Features**

**Restaurant Details:** Enter restaurant name, marketing spend, staff cost, raw material cost, number of customers, and average order value.
**Profit Prediction:** Predict estimated restaurant profit using the Random Forest Regression algorithm.
**Revenue Calculation:** Automatically calculate estimated revenue based on the number of customers and average order value.
**Expense Calculation:** Automatically calculate total restaurant expenses.
**Profit Margin:** Display the estimated profit margin in percentage.
**Model Evaluation:** Display the model's R² score and Mean Absolute Error (MAE).
**Save Predictions:** Save restaurant profit prediction details in an Excel file.
**View Records:** Display all previously saved restaurant prediction records.
**Clear Form:** Clear all input fields and prediction results.
**Input Validation:** Validate user inputs and prevent invalid entries.
**Excel Storage:** Store prediction details permanently using OpenPyXL.


**🛠️ Technologies Used**

Python
Tkinter (GUI)
NumPy
Scikit-learn
Random Forest Regression
OpenPyXL
Excel File Handling


**📂 Project Structure**

text
Restaurant-Profit-Predictions-System/
│
├── restaurant_profit_predictions.py
├── restaurant_profit_predictions.xlsx
└── README.md

**▶️ How to Run the Project**

Step 1: Install Python on your computer.

Step 2: Download or clone this repository.

Step 3: Open the project folder in VS Code or any Python editor.

Step 4: Install the required libraries:- pip install numpy scikit-learn openpyxl

Step 5: Run the following command in the terminal:- python restaurant_profit_predictions.py


**📋 Main Interface**

The application provides options to:

-Enter restaurant details.
-Predict restaurant profit.
-View estimated revenue and total expenses.
-Calculate profit margin.
-Save prediction records in Excel.
-View previously saved prediction records.
-Clear all input fields.

<img width="1365" height="721" alt="image" src="https://github.com/user-attachments/assets/7d4da654-24f2-48b8-a02b-d1cb0a7321aa" />




**🤖 Machine Learning Algorithm**

Random Forest Regression is used to predict restaurant profit.

The model considers the following input parameters:
-Marketing Spend
-Staff Cost
-Raw Material Cost
-Number of Customers
-Average Order Value
-The system predicts the estimated profit based on these input values.


**📚 What I Learned**

While creating this mini project, I learned:
-Python GUI development using Tkinter.
-Implementing Machine Learning using Scikit-learn.
-Training a Random Forest Regression model.
-Working with NumPy arrays and numerical data.
-Calculating restaurant revenue, expenses, and profit margins.
-Evaluating Machine Learning models using R² Score and MAE.
-Reading and writing Excel files using OpenPyXL.
-Performing input validation in Python.
-Connecting Machine Learning models with GUI applications.


**🚀 Future Improvements**

-Train the model using real-world restaurant datasets.
-Add monthly and yearly profit predictions.
-Generate graphical profit analysis and reports.
-Add restaurant performance comparison.
-Add an update and delete prediction option.
-Improve prediction accuracy using larger datasets.
-Develop a web-based version of the application.


**👨‍💻 Author**

Renuka Bhaise

**🙏 Thank You**

Thank you for visiting my project! I created this project to practice Python programming, improve my Machine Learning skills, learn GUI development using Tkinter, and understand Excel file handling with OpenPyXL.
