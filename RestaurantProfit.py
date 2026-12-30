
import os
import tkinter as tk
from tkinter import ttk, messagebox

import numpy as np
import openpyxl

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error


# ==========================================================
# 1. MACHINE LEARNING MODEL
# ==========================================================

rng = np.random.default_rng(42)
n_samples = 1000

marketing = rng.uniform(5000, 100000, n_samples)
staff = rng.uniform(10000, 150000, n_samples)
raw_material = rng.uniform(10000, 200000, n_samples)
customers = rng.uniform(100, 5000, n_samples)
order_value = rng.uniform(100, 1500, n_samples)

revenue = customers * order_value

profit = (
    revenue - marketing - staff - raw_material
    + rng.normal(0, 15000, n_samples)
)

X = np.column_stack([
    marketing,
    staff,
    raw_material,
    customers,
    order_value
])

y = profit

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(
    n_estimators=150,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

r2 = r2_score(y_test, predictions) * 100
mae = mean_absolute_error(y_test, predictions)


# ==========================================================
# 2. EXCEL SETUP
# ==========================================================

EXCEL_FILE = "restaurant_profit_predictions.xlsx"

SHEET_NAME = "Prediction History"

HEADERS = [
    "Restaurant Name",
    "Marketing Spend",
    "Staff Cost",
    "Raw Material Cost",
    "Number of Customers",
    "Average Order Value",
    "Estimated Revenue",
    "Total Expenses",
    "Predicted Value (Rs.)",
    "Profit Margin (%)"
]


def init_excel():

    if not os.path.exists(EXCEL_FILE):

        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = SHEET_NAME
        ws.append(HEADERS)

        wb.save(EXCEL_FILE)

    else:

        wb = openpyxl.load_workbook(EXCEL_FILE)

        if SHEET_NAME not in wb.sheetnames:
            ws = wb.create_sheet(SHEET_NAME)
        else:
            ws = wb[SHEET_NAME]

        # Update column headings without deleting old records.
        for column, heading in enumerate(HEADERS, start=1):
            ws.cell(row=1, column=column).value = heading

        wb.save(EXCEL_FILE)

    wb.close()


init_excel()


# ==========================================================
# 3. LAVENDER AND CREAM COLOUR THEME
# ==========================================================

BG = "#F5F0FA"
WHITE = "#FFFDF8"
NAVY = "#51445F"
BLUE = "#9B82B5"
TEAL = "#8BAEAA"
GREEN = "#8BAE9B"
RED = "#C98791"
PURPLE = "#8064A2"

TEXT = "#40364A"
MUTED = "#92869B"
BORDER = "#E8DFEC"

INPUT_BG = "#F0EAF6"
PLACEHOLDER = "#B4A8BD"
LIGHT_PURPLE = "#EAE1F2"
HOVER_PURPLE = "#806A9B"


# ==========================================================
# 4. CUSTOM BUTTON
# ==========================================================

class RoundedButton(tk.Canvas):

    def __init__(
        self,
        parent,
        text,
        command,
        color,
        hover_color,
        width=150,
        height=40
    ):

        super().__init__(
            parent,
            width=width,
            height=height,
            bg=parent["bg"],
            highlightthickness=0,
            cursor="hand2"
        )

        self.command = command
        self.color = color
        self.hover_color = hover_color
        self.text = text
        self.width = width
        self.height = height

        self.draw_button(color)

        self.bind(
            "<Enter>",
            lambda event: self.draw_button(hover_color)
        )

        self.bind(
            "<Leave>",
            lambda event: self.draw_button(color)
        )

        self.bind(
            "<Button-1>",
            lambda event: self.command()
        )

    def draw_button(self, color):

        self.delete("all")

        self.create_rectangle(
            2, 2,
            self.width - 2,
            self.height - 2,
            fill=color,
            outline=color
        )

        self.create_text(
            self.width / 2,
            self.height / 2,
            text=self.text,
            fill=WHITE,
            font=("Arial", 10, "bold")
        )


# ==========================================================
# 5. MAIN APPLICATION
# ==========================================================

class RestaurantProfitApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Restaurant Profit Predictions System"
        )

        # Automatically fit the available laptop screen.

        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()

        width = min(1100, screen_width - 30)
        height = min(690, screen_height - 65)

        x = (screen_width - width) // 2
        y = max(0, (screen_height - height) // 2 - 10)

        self.root.geometry(
            f"{width}x{height}+{x}+{y}"
        )

        self.root.minsize(850, 580)
        self.root.configure(bg=BG)
        self.root.resizable(True, True)

        self.current_prediction = None
        self.current_revenue = None
        self.current_expenses = None
        self.current_margin = None
        self.last_inputs = None

        self.create_header()
        self.create_dashboard()
        self.create_input_section()
        self.create_result_section()
        self.create_buttons()
        self.create_footer()

    # ======================================================
    # HEADER
    # ======================================================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg=NAVY,
            height=78
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="RESTAURANT PROFIT PREDICTIONS",
            font=("Arial", 20, "bold"),
            bg=NAVY,
            fg=WHITE
        ).pack(pady=(11, 2))

        tk.Label(
            header,
            text="MACHINE LEARNING BASED PROFIT ANALYSIS SYSTEM",
            font=("Arial", 9),
            bg=NAVY,
            fg="#E7DCEF"
        ).pack()

    # ======================================================
    # DASHBOARD
    # ======================================================

    def create_dashboard(self):

        dashboard = tk.Frame(
            self.root,
            bg=BG
        )

        dashboard.pack(
            fill="x",
            padx=25,
            pady=9
        )

        dashboard.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        self.create_info_card(
            dashboard,
            "ML ALGORITHM",
            "Random Forest",
            BLUE,
            0
        )

        self.create_info_card(
            dashboard,
            "MODEL R2 SCORE",
            f"{r2:.2f}%",
            TEAL,
            1
        )

        self.create_info_card(
            dashboard,
            "MEAN ABSOLUTE ERROR",
            f"Rs. {mae:,.0f}",
            PURPLE,
            2
        )

    def create_info_card(
        self,
        parent,
        heading,
        value,
        color,
        column
    ):

        card = tk.Frame(
            parent,
            bg=WHITE,
            highlightbackground=BORDER,
            highlightthickness=1,
            height=63
        )

        card.grid(
            row=0,
            column=column,
            padx=6,
            sticky="ew"
        )

        card.grid_propagate(False)

        tk.Label(
            card,
            text=heading,
            font=("Arial", 8, "bold"),
            bg=WHITE,
            fg=MUTED
        ).pack(pady=(8, 1))

        tk.Label(
            card,
            text=value,
            font=("Arial", 13, "bold"),
            bg=WHITE,
            fg=color
        ).pack()

    # ======================================================
    # INPUT SECTION
    # ======================================================

    def create_input_section(self):

        main = tk.Frame(
            self.root,
            bg=BG
        )

        main.pack(
            fill="x",
            padx=32,
            pady=3
        )

        tk.Label(
            main,
            text="Restaurant Details",
            font=("Arial", 15, "bold"),
            bg=BG,
            fg=NAVY
        ).pack(anchor="w")

        tk.Label(
            main,
            text="Enter the following information to predict restaurant profit.",
            font=("Arial", 9),
            bg=BG,
            fg=MUTED
        ).pack(anchor="w", pady=(1, 7))

        form = tk.Frame(
            main,
            bg=WHITE,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        form.pack(fill="x")

        self.fields = [
            ("Restaurant Name", "e.g. Food Palace"),
            ("Marketing Spend (Rs.)", "e.g. 25000"),
            ("Staff Cost (Rs.)", "e.g. 40000"),
            ("Raw Material Cost (Rs.)", "e.g. 50000"),
            ("Number of Customers", "e.g. 1000"),
            ("Average Order Value (Rs.)", "e.g. 300")
        ]

        self.entries = {}

        for idx, (label, placeholder) in enumerate(self.fields):

            column = idx % 2
            row = idx // 2

            cell = tk.Frame(
                form,
                bg=WHITE
            )

            cell.grid(
                row=row,
                column=column,
                padx=22,
                pady=7,
                sticky="ew"
            )

            tk.Label(
                cell,
                text=label,
                font=("Arial", 9, "bold"),
                bg=WHITE,
                fg=TEXT
            ).pack(
                anchor="w",
                pady=(0, 3)
            )

            entry = tk.Entry(
                cell,
                font=("Arial", 10),
                bg=INPUT_BG,
                fg=TEXT,
                relief="flat",
                highlightthickness=1,
                highlightbackground=BORDER,
                highlightcolor=BLUE
            )

            entry.pack(
                fill="x",
                ipady=6
            )

            entry.insert(0, placeholder)
            entry.config(fg=PLACEHOLDER)

            entry.bind(
                "<FocusIn>",
                lambda event, ent=entry, ph=placeholder:
                self.clear_placeholder(ent, ph)
            )

            entry.bind(
                "<FocusOut>",
                lambda event, ent=entry, ph=placeholder:
                self.restore_placeholder(ent, ph)
            )

            self.entries[label] = entry

        form.grid_columnconfigure(0, weight=1)
        form.grid_columnconfigure(1, weight=1)

    # ======================================================
    # PLACEHOLDERS
    # ======================================================

    def clear_placeholder(self, entry, placeholder):

        if entry.get() == placeholder:

            entry.delete(0, tk.END)
            entry.config(fg=TEXT)

    def restore_placeholder(self, entry, placeholder):

        if not entry.get().strip():

            entry.insert(0, placeholder)
            entry.config(fg=PLACEHOLDER)

    # ======================================================
    # RESULT SECTION
    # ======================================================

    def create_result_section(self):

        section = tk.Frame(
            self.root,
            bg=BG
        )

        section.pack(
            fill="x",
            padx=32,
            pady=10
        )

        tk.Label(
            section,
            text="Prediction Result",
            font=("Arial", 15, "bold"),
            bg=BG,
            fg=NAVY
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        card = tk.Frame(
            section,
            bg=WHITE,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.pack(fill="x")

        self.result_var = tk.StringVar(
            value="Your predicted profit will appear here."
        )

        tk.Label(
            card,
            textvariable=self.result_var,
            font=("Arial", 14, "bold"),
            bg=WHITE,
            fg=TEAL
        ).pack(pady=(10, 7))

        details = tk.Frame(
            card,
            bg=WHITE
        )

        details.pack(pady=(0, 10))

        self.revenue_var = tk.StringVar(
            value="Revenue: --"
        )

        self.expenses_var = tk.StringVar(
            value="Expenses: --"
        )

        self.margin_var = tk.StringVar(
            value="Profit Margin: --"
        )

        for variable in [
            self.revenue_var,
            self.expenses_var,
            self.margin_var
        ]:

            tk.Label(
                details,
                textvariable=variable,
                font=("Arial", 9, "bold"),
                bg=WHITE,
                fg=TEXT,
                width=27
            ).pack(
                side="left",
                padx=5
            )

    # ======================================================
    # BUTTONS
    # ======================================================

    def create_buttons(self):

        area = tk.Frame(
            self.root,
            bg=BG
        )

        area.pack(pady=12)

        RoundedButton(
            area,
            "PREDICT PROFIT",
            self.predict,
            GREEN,
            "#718F7F",
            165,
            40
        ).grid(row=0, column=0, padx=7)

        RoundedButton(
            area,
            "CLEAR",
            self.clear_fields,
            RED,
            "#B97882",
            115,
            40
        ).grid(row=0, column=1, padx=7)

        RoundedButton(
            area,
            "SAVE TO EXCEL",
            self.save_to_excel,
            BLUE,
            HOVER_PURPLE,
            150,
            40
        ).grid(row=0, column=2, padx=7)

        RoundedButton(
            area,
            "VIEW RECORDS",
            self.view_history,
            PURPLE,
            "#6E568C",
            150,
            40
        ).grid(row=0, column=3, padx=7)

    # ======================================================
    # FOOTER
    # ======================================================

    def create_footer(self):

        tk.Label(
            self.root,
            text="Python  |  Tkinter  |  Random Forest Regression  |  Excel",
            font=("Arial", 8),
            bg=BG,
            fg=MUTED
        ).pack(
            side="bottom",
            pady=7
        )

    # ======================================================
    # GET INPUT VALUES
    # ======================================================

    def get_input_values(self):

        name = self.entries["Restaurant Name"].get().strip()

        if not name or name.startswith("e.g."):

            raise ValueError(
                "Please enter restaurant name."
            )

        values = []

        for label, placeholder in self.fields[1:]:

            raw = self.entries[label].get().strip()

            if not raw or raw == placeholder:

                raise ValueError(
                    f"Please enter {label}."
                )

            try:
                value = float(raw)
            except ValueError:
                raise ValueError(
                    f"Please enter a valid number for {label}."
                )

            if not np.isfinite(value) or value < 0:

                raise ValueError(
                    f"Enter a valid positive value for {label}."
                )

            values.append(value)

        marketing, staff, raw, customers, order = values

        if not 5000 <= marketing <= 100000:

            raise ValueError(
                "Marketing Spend must be Rs. 5,000 to Rs. 1,00,000."
            )

        if not 10000 <= staff <= 150000:

            raise ValueError(
                "Staff Cost must be Rs. 10,000 to Rs. 1,50,000."
            )

        if not 10000 <= raw <= 200000:

            raise ValueError(
                "Raw Material Cost must be Rs. 10,000 to Rs. 2,00,000."
            )

        if not 100 <= customers <= 5000:

            raise ValueError(
                "Customers must be between 100 and 5000."
            )

        if customers != int(customers):

            raise ValueError(
                "Customers must be a whole number."
            )

        if not 100 <= order <= 1500:

            raise ValueError(
                "Average Order Value must be Rs. 100 to Rs. 1,500."
            )

        return name, values

    # ======================================================
    # PREDICT PROFIT
    # ======================================================

    def predict(self):

        try:

            name, values = self.get_input_values()

            prediction = float(
                model.predict([values])[0]
            )

            marketing, staff, raw, customers, order = values

            revenue = customers * order

            expenses = marketing + staff + raw

            margin = (
                prediction / revenue * 100
                if revenue > 0 else 0
            )

            self.current_prediction = prediction
            self.current_revenue = revenue
            self.current_expenses = expenses
            self.current_margin = margin

            self.last_inputs = (
                name,
                tuple(values)
            )

            self.result_var.set(
                f"Predicted Value: Rs. {prediction:,.2f}  |  {name}"
            )

            self.revenue_var.set(
                f"Revenue: Rs. {revenue:,.2f}"
            )

            self.expenses_var.set(
                f"Expenses: Rs. {expenses:,.2f}"
            )

            self.margin_var.set(
                f"Profit Margin: {margin:.2f}%"
            )

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

    # ======================================================
    # CLEAR FIELDS
    # ======================================================

    def clear_fields(self):

        for label, placeholder in self.fields:

            entry = self.entries[label]

            entry.delete(0, tk.END)
            entry.insert(0, placeholder)
            entry.config(fg=PLACEHOLDER)

        self.current_prediction = None
        self.current_revenue = None
        self.current_expenses = None
        self.current_margin = None
        self.last_inputs = None

        self.result_var.set(
            "Your predicted profit will appear here."
        )

        self.revenue_var.set("Revenue: --")
        self.expenses_var.set("Expenses: --")
        self.margin_var.set("Profit Margin: --")

    # ======================================================
    # SAVE PREDICTION TO EXCEL
    # ======================================================

    def save_to_excel(self):

        if self.current_prediction is None:

            messagebox.showwarning(
                "No Prediction",
                "Please predict profit before saving."
            )

            return

        try:

            name, values = self.get_input_values()

            if (name, tuple(values)) != self.last_inputs:

                messagebox.showwarning(
                    "Details Changed",
                    "Please predict again before saving."
                )

                return

            row = [
                name,
                *values,
                round(self.current_revenue, 2),
                round(self.current_expenses, 2),
                round(self.current_prediction, 2),
                round(self.current_margin, 2)
            ]

            wb = openpyxl.load_workbook(EXCEL_FILE)

            ws = wb[SHEET_NAME]

            # Keep the Excel headings updated.
            for column, heading in enumerate(HEADERS, start=1):
                ws.cell(row=1, column=column).value = heading

            # Save the predicted value as a separate column.
            ws.append(row)

            wb.save(EXCEL_FILE)
            wb.close()

            messagebox.showinfo(
                "Success",
                "Prediction saved to Excel successfully!\n\n"
                "Predicted Value has also been saved."
            )

        except (ValueError, OSError, PermissionError) as error:

            messagebox.showerror(
                "Save Error",
                str(error)
            )

    # ======================================================
    # VIEW SAVED RECORDS
    # ======================================================

    def view_history(self):

        try:

            wb = openpyxl.load_workbook(
                EXCEL_FILE,
                data_only=True
            )

            ws = wb[SHEET_NAME]

            rows = list(
                ws.iter_rows(values_only=True)
            )

            wb.close()

            history = tk.Toplevel(self.root)

            history.title(
                "Restaurant Prediction History"
            )

            history.geometry("1100x420")
            history.configure(bg=BG)

            tk.Label(
                history,
                text="Restaurant Prediction History",
                font=("Arial", 16, "bold"),
                bg=NAVY,
                fg=WHITE,
                pady=12
            ).pack(fill="x")

            if len(rows) <= 1:

                tk.Label(
                    history,
                    text="No records saved yet.",
                    bg=BG,
                    fg=TEXT,
                    font=("Arial", 12)
                ).pack(pady=50)

                return

            style = ttk.Style()
            style.theme_use("clam")

            style.configure(
                "Treeview",
                background=WHITE,
                foreground=TEXT,
                fieldbackground=WHITE,
                rowheight=30,
                font=("Arial", 9)
            )

            style.configure(
                "Treeview.Heading",
                background=NAVY,
                foreground=WHITE,
                font=("Arial", 9, "bold")
            )

            style.map(
                "Treeview",
                background=[("selected", LIGHT_PURPLE)],
                foreground=[("selected", NAVY)]
            )

            frame = tk.Frame(
                history,
                bg=BG
            )

            frame.pack(
                fill="both",
                expand=True,
                padx=10,
                pady=10
            )

            tree = ttk.Treeview(
                frame,
                columns=HEADERS,
                show="headings"
            )

            for column in HEADERS:

                tree.heading(
                    column,
                    text=column
                )

                tree.column(
                    column,
                    width=145,
                    anchor="center"
                )

            scroll_y = ttk.Scrollbar(
                frame,
                orient="vertical",
                command=tree.yview
            )

            scroll_x = ttk.Scrollbar(
                frame,
                orient="horizontal",
                command=tree.xview
            )

            tree.configure(
                yscrollcommand=scroll_y.set,
                xscrollcommand=scroll_x.set
            )

            tree.grid(
                row=0,
                column=0,
                sticky="nsew"
            )

            scroll_y.grid(
                row=0,
                column=1,
                sticky="ns"
            )

            scroll_x.grid(
                row=1,
                column=0,
                sticky="ew"
            )

            frame.rowconfigure(0, weight=1)
            frame.columnconfigure(0, weight=1)

            for row in rows[1:]:

                tree.insert(
                    "",
                    tk.END,
                    values=row
                )

        except (OSError, PermissionError, KeyError) as error:

            messagebox.showerror(
                "History Error",
                str(error)
            )


# ==========================================================
# 6. RUN APPLICATION
# ==========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = RestaurantProfitApp(root)

    root.mainloop()
