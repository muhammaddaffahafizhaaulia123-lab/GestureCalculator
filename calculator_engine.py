# calculator_engine.py

class CalculatorEngine:
    def __init__(self):
        self.reset()

    def reset(self):
        """Reset semua state kalkulator."""
        self.current_number = ""
        self.previous_number = ""
        self.operator = None
        self.result = None

    def input_number(self, number):
        """
        Menambahkan digit angka ke current_number.
        number: integer 0–9
        """
        self.current_number += str(number)

    def set_operator(self, op):
        """
        Set operator kalkulator: +, -, *, /
        """
        # Jika sebelumnya sudah ada angka dan operator, selesaikan dulu
        if self.current_number and self.previous_number and self.operator:
            self.calculate()

        # Pindahkan current ke previous
        self.previous_number = self.current_number
        self.current_number = ""
        self.operator = op

    def calculate(self):
        """
        Menghitung hasil berdasarkan previous_number, operator, current_number.
        """
        if not self.previous_number or not self.current_number or not self.operator:
            return None

        a = float(self.previous_number)
        b = float(self.current_number)

        if self.operator == "+":
            self.result = a + b
        elif self.operator == "-":
            self.result = a - b
        elif self.operator == "*":
            self.result = a * b
        elif self.operator == "/":
            self.result = a / b if b != 0 else "Error"
        else:
            self.result = None

        # Setelah hitung, set result sebagai current_number
        self.current_number = str(self.result)
        self.previous_number = ""
        self.operator = None

        return self.result

    def get_display(self):
        """
        Mengembalikan tampilan string untuk UI.
        """
        if self.current_number:
            return self.current_number

        if self.previous_number:
            return self.previous_number

        return "0"
