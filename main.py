import tkinter as tk
from tkinter import ttk, messagebox


class CheckDigitBuilder:
    def __init__(self, root):
        self.root = root
        self.root.title("Check-Digit Builder")
        self.root.geometry("950x680")
        self.root.minsize(750, 580)
        self.root.configure(bg="#edf2f7")

        self.create_interface()

    def create_interface(self):
        header = tk.Frame(self.root, bg="#243b55", pady=18)
        header.pack(fill="x")

        tk.Label(
            header,
            text="CHECK-DIGIT BUILDER",
            font=("Arial", 21, "bold"),
            bg="#243b55",
            fg="white"
        ).pack()

        tk.Label(
            header,
            text="Calculate check digits and understand every step",
            font=("Arial", 10),
            bg="#243b55",
            fg="#dce6f1"
        ).pack(pady=(5, 0))

        main = tk.Frame(self.root, bg="#edf2f7", padx=22, pady=18)
        main.pack(fill="both", expand=True)

        # Input section
        input_frame = ttk.LabelFrame(
            main, text="Check-Digit Calculator", padding=15
        )
        input_frame.pack(fill="x", pady=(0, 14))

        tk.Label(
            input_frame,
            text="Enter a number (digits only):",
            font=("Arial", 10, "bold")
        ).grid(row=0, column=0, sticky="w", pady=7)

        self.number_entry = ttk.Entry(input_frame, font=("Arial", 12))
        self.number_entry.grid(
            row=0, column=1, sticky="ew", padx=12, pady=7
        )

        tk.Label(
            input_frame,
            text="Select calculation rule:",
            font=("Arial", 10, "bold")
        ).grid(row=1, column=0, sticky="w", pady=7)

        self.rule_var = tk.StringVar(value="Luhn Algorithm")

        self.rule_box = ttk.Combobox(
            input_frame,
            textvariable=self.rule_var,
            values=[
                "Luhn Algorithm",
                "Simple Modulo 10",
                "Alternating Weight Modulo 10"
            ],
            state="readonly",
            font=("Arial", 10)
        )
        self.rule_box.grid(
            row=1, column=1, sticky="ew", padx=12, pady=7
        )

        input_frame.columnconfigure(1, weight=1)

        button_frame = tk.Frame(input_frame)
        button_frame.grid(
            row=2, column=0, columnspan=2, sticky="w", pady=(12, 0)
        )

        ttk.Button(
            button_frame,
            text="Calculate Check Digit",
            command=self.calculate
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear
        ).pack(side="left")

        # Result section
        result_frame = ttk.LabelFrame(
            main, text="Final Result", padding=15
        )
        result_frame.pack(fill="x", pady=(0, 14))

        self.result_label = tk.Label(
            result_frame,
            text="Your check digit will appear here",
            font=("Arial", 16, "bold"),
            fg="#243b55",
            bg="white",
            pady=17
        )
        self.result_label.pack(fill="x")

        # Steps section
        steps_frame = ttk.LabelFrame(
            main, text="Calculation Steps", padding=12
        )
        steps_frame.pack(fill="both", expand=True)

        self.steps_text = tk.Text(
            steps_frame,
            font=("Consolas", 10),
            wrap="word",
            height=12,
            bg="white",
            relief="flat",
            padx=10,
            pady=10
        )
        self.steps_text.pack(
            side="left", fill="both", expand=True
        )

        scrollbar = ttk.Scrollbar(
            steps_frame,
            orient="vertical",
            command=self.steps_text.yview
        )
        scrollbar.pack(side="right", fill="y")
        self.steps_text.configure(yscrollcommand=scrollbar.set)

        self.status_label = tk.Label(
            main,
            text="Ready. Enter a number to begin.",
            bg="#edf2f7",
            fg="#526579",
            anchor="w",
            font=("Arial", 9)
        )
        self.status_label.pack(fill="x", pady=(10, 0))

    def calculate(self):
        number = self.number_entry.get().strip()

        if not number:
            messagebox.showwarning(
                "Missing Input", "Please enter a number."
            )
            return

        if not number.isdigit():
            messagebox.showerror(
                "Invalid Input",
                "Please enter digits only. Spaces and special characters are not allowed."
            )
            return

        rule = self.rule_var.get()

        if rule == "Luhn Algorithm":
            check_digit, steps = self.luhn_check_digit(number)
        elif rule == "Simple Modulo 10":
            check_digit, steps = self.simple_modulo(number)
        else:
            check_digit, steps = self.weighted_modulo(number)

        self.steps_text.delete("1.0", tk.END)
        self.steps_text.insert(tk.END, "\n".join(steps))

        self.result_label.config(
            text=f"Input: {number}     |     Check Digit: {check_digit}",
            fg="#087f5b"
        )

        self.status_label.config(
            text=f"Calculation completed successfully using {rule}."
        )

    def luhn_check_digit(self, number):
        steps = ["RULE: LUHN ALGORITHM", "-" * 45]
        total = 0

        digits = [int(digit) for digit in number[::-1]]

        steps.append("Read the input digits from right to left:")
        steps.append(str(digits))
        steps.append("")

        for position, digit in enumerate(digits):
            if position % 2 == 0:
                value = digit * 2

                if value > 9:
                    value -= 9

                steps.append(
                    f"Digit {digit}: double it -> {digit * 2}; "
                    f"adjusted value -> {value}"
                )
            else:
                value = digit
                steps.append(f"Digit {digit}: keep unchanged -> {value}")

            total += value

        check_digit = (10 - (total % 10)) % 10

        steps.append("")
        steps.append(f"Total of adjusted values = {total}")
        steps.append(f"Remainder = {total} % 10 = {total % 10}")
        steps.append(
            f"Check digit = (10 - {total % 10}) % 10 = {check_digit}"
        )

        return check_digit, steps

    def simple_modulo(self, number):
        steps = ["RULE: SIMPLE MODULO 10", "-" * 45]

        digits = [int(digit) for digit in number]
        total = sum(digits)

        steps.append(f"Input digits: {digits}")
        steps.append("Add all digits:")

        for digit in digits:
            steps.append(f"  Add {digit}")

        check_digit = (10 - (total % 10)) % 10

        steps.append("")
        steps.append(f"Sum of digits = {total}")
        steps.append(f"Remainder = {total} % 10 = {total % 10}")
        steps.append(
            f"Check digit = (10 - {total % 10}) % 10 = {check_digit}"
        )

        return check_digit, steps

    def weighted_modulo(self, number):
        steps = ["RULE: ALTERNATING WEIGHT MODULO 10", "-" * 45]
        total = 0

        digits = [int(digit) for digit in number[::-1]]

        steps.append("Read digits from right to left.")
        steps.append("Apply weights 2, 1, 2, 1, and so on.")
        steps.append("")

        for position, digit in enumerate(digits):
            weight = 2 if position % 2 == 0 else 1
            product = digit * weight
            total += product

            steps.append(
                f"Digit {digit} x weight {weight} = {product}"
            )

        check_digit = (10 - (total % 10)) % 10

        steps.append("")
        steps.append(f"Sum of weighted values = {total}")
        steps.append(f"Remainder = {total} % 10 = {total % 10}")
        steps.append(
            f"Check digit = (10 - {total % 10}) % 10 = {check_digit}"
        )

        return check_digit, steps

    def clear(self):
        self.number_entry.delete(0, tk.END)
        self.steps_text.delete("1.0", tk.END)

        self.result_label.config(
            text="Your check digit will appear here",
            fg="#243b55"
        )

        self.status_label.config(
            text="Ready. Enter a number to begin."
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = CheckDigitBuilder(root)
    root.mainloop()