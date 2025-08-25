import sys
from PySide2.QtWidgets import QApplication, QMainWindow, QFileDialog
from app.ui_main_window import Ui_MainWindow
from app import calculator

class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Connect signals to slots
        self.ui.pushButton_browse1.clicked.connect(lambda: self.browse_file(self.ui.lineEdit_file1))
        self.ui.pushButton_browse2.clicked.connect(lambda: self.browse_file(self.ui.lineEdit_file2))
        self.ui.pushButton_calculate.clicked.connect(self.calculate)

    def browse_file(self, line_edit):
        file_path, _ = QFileDialog.getOpenFileName(self, "Open CSV", "", "CSV Files (*.csv)")
        if file_path:
            line_edit.setText(file_path)

    def calculate(self):
        file1 = self.ui.lineEdit_file1.text()
        file2 = self.ui.lineEdit_file2.text()
        method = self.ui.comboBox_method.currentText()

        if not file1 or not file2:
            self.ui.textEdit_results.setText("Please select two files.")
            return

        try:
            data1 = calculator.get_data_from_csv(file1)
            data2 = calculator.get_data_from_csv(file2)

            results = calculator.calculate_correlation(data1, data2, method)

            # Format and display results
            self.ui.textEdit_results.clear()
            self.ui.textEdit_results.append(f"Method: {method}\n")
            if len(results) == 1:
                self.ui.textEdit_results.append(f"Correlation: {results[0]:.4f}")
            else:
                for i, res in enumerate(results):
                    self.ui.textEdit_results.append(f"Correlation for column {i+2} vs column {i+2}: {res:.4f}")

        except Exception as e:
            self.ui.textEdit_results.setText(f"An error occurred:\n{e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
