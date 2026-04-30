import tkinter as tk
from tkinter import messagebox


class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Calculator')
        self.geometry('340x480')
        self.resizable(False, False)
        self.expression = ''
        self.input_text = tk.StringVar()

        self.create_widgets()
        self.bind_events()

    def create_widgets(self):
        display_frame = tk.Frame(self, bg='#222')
        display_frame.pack(expand=True, fill='both')

        input_field = tk.Entry(
            display_frame,
            textvariable=self.input_text,
            font=('Segoe UI', 28),
            bd=0,
            bg='#222',
            fg='#fff',
            justify='right',
            insertbackground='#fff'
        )
        input_field.pack(expand=True, fill='both', padx=10, pady=20)

        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['+/-', '0', '.', '=']
        ]

        button_frame = tk.Frame(self, bg='#000')
        button_frame.pack(expand=True, fill='both')

        for row in buttons:
            row_frame = tk.Frame(button_frame, bg='#000')
            row_frame.pack(expand=True, fill='both')
            for label in row:
                button = tk.Button(
                    row_frame,
                    text=label,
                    font=('Segoe UI', 22),
                    fg='#fff',
                    bg='#333',
                    bd=0,
                    activebackground='#555',
                    activeforeground='#fff',
                    command=lambda value=label: self.on_button_click(value)
                )
                button.pack(side='left', expand=True, fill='both', padx=2, pady=2)

    def bind_events(self):
        self.bind('<Return>', lambda event: self.on_button_click('='))
        self.bind('<BackSpace>', lambda event: self.on_button_click('⌫'))
        self.bind('<Escape>', lambda event: self.on_button_click('C'))
        for key in '0123456789.+-*/%':
            self.bind(key, lambda event, value=key: self.on_button_click(value))

    def on_button_click(self, value):
        if value == 'C':
            self.clear()
        elif value == '⌫':
            self.backspace()
        elif value == '=':
            self.calculate()
        elif value == '+/-':
            self.toggle_sign()
        elif value == '%':
            self.percent()
        else:
            self.append_value(value)

    def append_value(self, value):
        if self.expression == 'Error':
            self.expression = ''
        self.expression += str(value)
        self.input_text.set(self.expression)

    def clear(self):
        self.expression = ''
        self.input_text.set('')

    def backspace(self):
        self.expression = self.expression[:-1]
        self.input_text.set(self.expression)

    def toggle_sign(self):
        if not self.expression:
            return
        try:
            value = float(self.expression)
            if value == 0:
                return
            self.expression = str(-value)
            if self.expression.endswith('.0'):
                self.expression = self.expression[:-2]
            self.input_text.set(self.expression)
        except Exception:
            self.input_text.set('Error')
            self.expression = ''

    def percent(self):
        try:
            value = eval(self.safe_expression(self.expression))
            self.expression = str(value / 100)
            self.input_text.set(self.expression)
        except Exception:
            self.input_text.set('Error')
            self.expression = ''

    def calculate(self):
        try:
            result = eval(self.safe_expression(self.expression))
            self.expression = str(result)
            self.input_text.set(self.expression)
        except Exception:
            self.input_text.set('Error')
            self.expression = ''

    def safe_expression(self, expression):
        allowed = '0123456789.+-*/() '
        filtered = ''.join(ch for ch in expression if ch in allowed)
        return filtered


if __name__ == '__main__':
    app = Calculator()
    app.mainloop()
