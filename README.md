BMI Calculator (PyQt5)
About This Project
This is a simple BMI (Body Mass Index) Calculator that I built using Python and PyQt5. The goal of the project was to create a GUI application where users can enter their weight and height, choose the unit system, and calculate their BMI.
The app also shows which category the BMI falls into (Underweight, Normal, Overweight, or Obese) based on the NIH guidelines.
This project helped me practice working with PyQt, handling button events, and organizing code using classes.
What the Program Does
Lets the user choose between:
Metric (kg, cm)
Imperial (lbs, inches)
Takes weight and height as input
Calculates BMI when the button is clicked

Displays:
The BMI value (rounded to 1 decimal place)
The BMI category
Highlights the correct BMI category using colors

Has a menu bar with:
Clear (resets everything)
Exit (closes the app)
Help (explains how to use it)
It also shows an error message if the user enters invalid input (like letters or negative numbers).

BMI Formula Used
Metric:
BMI = weight (kg) / (height in meters)^2
Note: If height is entered in cm, the program converts it to meters automatically.
Imperial:
BMI = (weight (lbs) / height (inches)^2) × 703
BMI Categories (NIH Standard)

Underweight: Less than 18.5
Normal weight: 18.5 – 24.9
Overweight: 25 – 29.9
Obese: 30 or more

How to Run the Program
Make sure Python 3 is installed.
Install PyQt5 by running:
pip install PyQt5

Run the program:
python bmi_calculator.py
The application window should open after that.

How to Use It
Select the unit type (Metric or Imperial).
Enter your weight.
Enter your height.
Click Calculate BMI.
The BMI value will appear along with the category.

Example 1:

Weight: 80 kg
Height: 190 cm

BMI: 22.2
Category: Normal weight

Example 2:

Weight: 200 lbs
Height: 65 inches

BMI: 33.3
Category: Obese