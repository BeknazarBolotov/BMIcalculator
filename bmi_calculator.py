import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QComboBox,
    QMessageBox, QAction
)
from PyQt5.QtCore import Qt


class BMICalculator(QMainWindow):
    """
    BMI Calculator Application using PyQt5
    Calculates BMI and displays status according to NIH guidelines.
    """

    def __init__(self):
        super().__init__()
        self.setWindowTitle("BMI Calculator")
        self.setGeometry(200, 200, 600, 400)

        self.initUI()

    def initUI(self):
        """Initialize the User Interface."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()

        # -------- UNIT SELECTION --------
        self.unit_combo = QComboBox()
        self.unit_combo.addItems(["Metric (kg, cm)", "Imperial (lbs, inches)"])
        main_layout.addWidget(QLabel("Units"))
        main_layout.addWidget(self.unit_combo)

        # -------- WEIGHT INPUT --------
        self.weight_input = QLineEdit()
        self.weight_input.setPlaceholderText("Enter Weight")
        main_layout.addWidget(QLabel("Weight"))
        main_layout.addWidget(self.weight_input)

        # -------- HEIGHT INPUT --------
        self.height_input = QLineEdit()
        self.height_input.setPlaceholderText("Enter Height")
        main_layout.addWidget(QLabel("Height"))
        main_layout.addWidget(self.height_input)

        # -------- CALCULATE BUTTON --------
        self.calc_button = QPushButton("Calculate BMI")
        self.calc_button.clicked.connect(self.calculate_bmi)
        main_layout.addWidget(self.calc_button)

        # -------- BMI DISPLAY --------
        self.bmi_display = QLabel("Your BMI: ")
        self.bmi_display.setAlignment(Qt.AlignCenter)
        self.bmi_display.setStyleSheet("""
            background-color: #4CAF50;
            color: white;
            font-size: 26px;
            font-weight: bold;
            padding: 20px;
        """)
        main_layout.addWidget(self.bmi_display)

        # -------- CATEGORY BAR --------
        category_layout = QHBoxLayout()

        self.underweight = QLabel("Underweight\n< 18.5")
        self.normal = QLabel("Normal weight\n18.5 - 25")
        self.overweight = QLabel("Overweight\n25 - 30")
        self.obese = QLabel("Obese\n> 30")

        self.categories = [
            self.underweight,
            self.normal,
            self.overweight,
            self.obese
        ]

        # Default styles
        self.reset_category_styles()

        for label in self.categories:
            label.setAlignment(Qt.AlignCenter)
            category_layout.addWidget(label)

        main_layout.addLayout(category_layout)

        central_widget.setLayout(main_layout)

        # -------- MENU BAR --------
        self.create_menu()

    def create_menu(self):
        """Create Menu Bar with File and Help options."""
        menubar = self.menuBar()

        # File Menu
        file_menu = menubar.addMenu("File")

        clear_action = QAction("Clear", self)
        clear_action.triggered.connect(self.clear_fields)
        file_menu.addAction(clear_action)

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Help Menu
        help_menu = menubar.addMenu("Help")

        help_action = QAction("How to Use", self)
        help_action.triggered.connect(self.show_help)
        help_menu.addAction(help_action)

    def calculate_bmi(self):
        """Calculate BMI based on user input."""
        try:
            weight = float(self.weight_input.text())
            height = float(self.height_input.text())

            if weight <= 0 or height <= 0:
                raise ValueError

            # Metric
            if self.unit_combo.currentIndex() == 0:
                height = height / 100  # convert cm to meters
                bmi = weight / (height ** 2)
            else:
                # Imperial
                bmi = (weight / (height ** 2)) * 703

            self.bmi_display.setText(f"Your BMI: {bmi:.1f}")
            self.update_category_highlight(bmi)

        except ValueError:
            QMessageBox.warning(self, "Input Error",
                                "Please enter valid positive numbers for weight and height.")

    def update_category_highlight(self, bmi):
        """Highlight the correct BMI category."""
        self.reset_category_styles()

        if bmi < 18.5:
            self.highlight(self.underweight, "#FFA500")
        elif 18.5 <= bmi < 25:
            self.highlight(self.normal, "#4CAF50")
        elif 25 <= bmi < 30:
            self.highlight(self.overweight, "#FF8C00")
        else:
            self.highlight(self.obese, "#FF0000")

    def highlight(self, label, color):
        """Highlight selected BMI category."""
        label.setStyleSheet(f"""
            background-color: {color};
            color: white;
            font-weight: bold;
            padding: 15px;
            border: 2px solid black;
        """)

    def reset_category_styles(self):
        """Reset all category styles."""
        styles = [
            ("#FFD580", self.underweight),
            ("#90EE90", self.normal),
            ("#FFCC99", self.overweight),
            ("#FF9999", self.obese)
        ]

        for color, label in styles:
            label.setStyleSheet(f"""
                background-color: {color};
                padding: 15px;
                font-weight: normal;
            """)

    def clear_fields(self):
        """Clear input and reset display."""
        self.weight_input.clear()
        self.height_input.clear()
        self.bmi_display.setText("Your BMI: ")
        self.reset_category_styles()

    def show_help(self):
        """Display help information."""
        QMessageBox.information(
            self,
            "How to Use BMI Calculator",
            "1. Select your unit system.\n"
            "2. Enter your weight and height.\n"
            "3. Click 'Calculate BMI'.\n\n"
            "BMI Categories:\n"
            "Underweight: < 18.5\n"
            "Normal weight: 18.5 - 24.9\n"
            "Overweight: 25 - 29.9\n"
            "Obese: 30 or greater"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BMICalculator()
    window.show()
    sys.exit(app.exec_())