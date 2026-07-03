import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("计算器")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        self.expression = ""
        self.result_var = tk.StringVar()
        
        self.create_widgets()
    
    def create_widgets(self):
        # 显示框
        display_frame = tk.Frame(self.root, height=60)
        display_frame.pack(fill=tk.X, padx=10, pady=10)
        
        display = tk.Entry(
            display_frame, 
            textvariable=self.result_var,
            font=("Arial", 20),
            justify=tk.RIGHT,
            bd=5,
            relief=tk.RIDGE
        )
        display.pack(fill=tk.BOTH, expand=True)
        
        # 按钮布局
        button_frame = tk.Frame(self.root)
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['C', '0', '.', '+'],
            ['=', '←']
        ]
        
        for row_idx, row in enumerate(buttons):
            row_frame = tk.Frame(button_frame)
            row_frame.pack(fill=tk.BOTH, expand=True, pady=2)
            
            for col_idx, text in enumerate(row):
                if text == '=':
                    btn = tk.Button(
                        row_frame,
                        text=text,
                        font=("Arial", 14),
                        bg="#4CAF50",
                        fg="white",
                        command=self.calculate
                    )
                    btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=1)
                elif text == 'C':
                    btn = tk.Button(
                        row_frame,
                        text=text,
                        font=("Arial", 14),
                        bg="#f44336",
                        fg="white",
                        command=self.clear
                    )
                    btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=1)
                elif text == '←':
                    btn = tk.Button(
                        row_frame,
                        text=text,
                        font=("Arial", 14),
                        bg="#FF9800",
                        fg="white",
                        command=self.backspace
                    )
                    btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=1)
                else:
                    btn = tk.Button(
                        row_frame,
                        text=text,
                        font=("Arial", 14),
                        command=lambda t=text: self.append(t)
                    )
                    btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=1)
    
    def append(self, value):
        self.expression += value
        self.result_var.set(self.expression)
    
    def clear(self):
        self.expression = ""
        self.result_var.set("")
    
    def backspace(self):
        self.expression = self.expression[:-1]
        self.result_var.set(self.expression)
    
    def calculate(self):
        try:
            # 安全地计算表达式
            result = eval(self.expression)
            self.result_var.set(str(result))
            self.expression = str(result)
        except ZeroDivisionError:
            messagebox.showerror("错误", "除数不能为零！")
            self.clear()
        except Exception:
            messagebox.showerror("错误", "表达式无效！")
            self.clear()

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
