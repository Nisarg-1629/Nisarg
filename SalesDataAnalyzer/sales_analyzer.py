import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class SalesDataAnalyzer:
    def __init__(self):
        self.data = None
        self.fig = None

    def load_data(self, path):
        try:
            self.data = pd.read_csv(path)
            print("Dataset loaded successfully!")
        except Exception as e:
            print(f"Error: {e}")

    def explore_data(self):
        if self.data is None: return print("Load data first!")
        print("\n== Explore Data ==")
        print("1. Display the first 5 rows")
        print("2. Display the last 5 rows")
        print("3. Display column names")
        print("4. Display data types")
        print("5. Display basic info")
        ch = input("Enter your choice: ").strip()
        if ch == "1": print(self.data.head())
        elif ch == "2": print(self.data.tail())
        elif ch == "3": print(list(self.data.columns))
        elif ch == "4": print(self.data.dtypes)
        elif ch == "5": self.data.info()

    def dataframe_ops(self):
        if self.data is None: return print("Load data first!")
        print("\n== Perform DataFrame Operations ==")
        print("1. NumPy Array & Math Operations")
        print("2. Sort by Sales")
        print("3. Filter by Region")
        print("4. GroupBy Aggregations (Sum/Mean/Count)")
        print("5. Create Pivot Table")
        ch = input("Enter your choice: ").strip()
        if ch == "1":
            arr = self.data["Sales"].dropna().to_numpy()
            print("First 5:", arr[:5], "\n+10%:", np.round(arr[:5] * 1.1, 2))
        elif ch == "2": print(self.data.sort_values("Sales", ascending=False))
        elif ch == "3":
            reg = input("Enter Region: ")
            print(self.data[self.data["Region"].str.lower() == reg.lower()])
        elif ch == "4": print(self.data.groupby("Region")["Sales"].agg(["sum", "mean", "count"]))
        elif ch == "5": print(pd.pivot_table(self.data, values="Sales", index="Region", columns="Product", aggfunc="sum", fill_value=0))

    def clean_data(self):
        if self.data is None: return print("Load data first!")
        print("\n== Handle Missing Data ==")
        print("1. Display rows with missing values")
        print("2. Fill missing values with mean")
        print("3. Drop rows with missing values")
        print("4. Replace missing values with a specific value")
        ch = input("Enter your choice: ").strip()
        if ch == "1":
            m = self.data[self.data.isnull().any(axis=1)]
            print("No missing values found in the dataset!" if m.empty else m)
        elif ch == "2":
            self.data.fillna(self.data.mean(numeric_only=True), inplace=True)
            print("Missing values filled with mean.")
        elif ch == "3":
            self.data.dropna(inplace=True)
            print("Rows with missing values dropped.")
        elif ch == "4":
            self.data.fillna(float(input("Enter value: ")), inplace=True)
            print("Missing values replaced.")

    def stats(self):
        if self.data is None: return print("Load data first!")
        print("\n== Descriptive Statistics ==")
        print(self.data.describe())
        print("\nStandard Deviation:\n", self.data.std(numeric_only=True))

    def visualize(self):
        if self.data is None: return print("Load data first!")
        print("\n== Data Visualization ==")
        print("1. Bar Plot")
        print("2. Line Plot")
        print("3. Scatter Plot")
        print("4. Pie Chart")
        print("5. Histogram")
        print("6. Stack Plot")
        print("7. Seaborn Heatmap")
        ch = input("Enter your choice: ").strip()
        self.fig, ax = plt.subplots(figsize=(7, 4))
        if ch == "1": self.data.groupby("Product")["Sales"].sum().plot(kind="bar", ax=ax, title="Sales by Product")
        elif ch == "2": self.data.groupby("Year")["Sales"].sum().plot(kind="line", marker="o", ax=ax, title="Sales by Year")
        elif ch == "3":
            print("\n== Scatter Plot ==")
            x = input("Enter x-axis column name: ").strip()
            y = input("Enter y-axis column name: ").strip()
            print("Generating scatter plot...")
            ax.scatter(self.data[x], self.data[y])
            ax.set(title=f"{y} vs {x}", xlabel=x, ylabel=y)
        elif ch == "4": self.data.groupby("Region")["Sales"].sum().plot(kind="pie", autopct="%1.1f%%", ax=ax)
        elif ch == "5": ax.hist(self.data["Sales"].dropna(), bins=6); ax.set_title("Sales Histogram")
        elif ch == "6":
            g = self.data.groupby("Year")[["Sales", "Profit"]].sum()
            ax.stackplot(g.index, g["Sales"], g["Profit"], labels=["Sales", "Profit"])
            ax.legend(); ax.set_title("Sales & Profit Stack Plot")
        elif ch == "7": sns.heatmap(self.data.corr(numeric_only=True), annot=True, ax=ax)
        plt.tight_layout(); plt.show()
        print("Plot displayed successfully!")

    def save_plot(self):
        if self.fig is None: return print("Create a plot first!")
        print("\n== Save Visualization ==")
        name = input("Enter file name to save the plot (e.g., scatter_plot.png): ").strip() or "plot.png"
        self.fig.savefig(name)
        print(f"Visualization saved as {name} successfully!")


app = SalesDataAnalyzer()
while True:
    print("\n========== Data Analysis & Visualization Program ==========")
    print("Please select an option:")
    print("1. Load Dataset")
    print("2. Explore Data")
    print("3. Perform DataFrame Operations")
    print("4. Handle Missing Data")
    print("5. Generate Descriptive Statistics")
    print("6. Data Visualization")
    print("7. Save Visualization")
    print("8. Exit")
    print("============================================================")
    c = input("\nEnter your choice: ").strip()
    if c == "1":
        print("\n== Load Dataset ==")
        app.load_data(input("Enter the path of the dataset (CSV file): ").strip())
    elif c == "2": app.explore_data()
    elif c == "3": app.dataframe_ops()
    elif c == "4": app.clean_data()
    elif c == "5": app.stats()
    elif c == "6": app.visualize()
    elif c == "7": app.save_plot()
    elif c == "8":
        print("\nExiting the program. Goodbye!")
        break
    else:
        print("Invalid choice!")
