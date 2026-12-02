from operator import add, mul, sub, truediv
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QWidget,
)


OPERATIONS = {"+": add, "−": sub, "×": mul, "÷": truediv}


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор")
        self.setMinimumWidth(320)

        self.left = QLineEdit()
        self.right = QLineEdit()
        self.result = QLabel()
        self.result.setWordWrap(True)

        buttons = QHBoxLayout()
        for symbol, operation in OPERATIONS.items():
            button = QPushButton(symbol)
            button.clicked.connect(
                lambda checked, operation=operation: self.calculate(operation)
            )
            buttons.addWidget(button)

        form = QFormLayout(self)
        form.addRow("Первое число", self.left)
        form.addRow("Второе число", self.right)
        form.addRow(buttons)
        form.addRow("Результат", self.result)

    def calculate(self, operation):
        try:
            left = float(self.left.text().replace(",", "."))
            right = float(self.right.text().replace(",", "."))
            result = operation(left, right)
        except ValueError:
            self.result.setText("Введите два числа.")
        except ZeroDivisionError:
            self.result.setText("На ноль делить нельзя.")
        else:
            self.result.setText(f"{result:.15g}")


def main():
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
