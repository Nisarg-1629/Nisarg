import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")


class TitanicAnalyzer:
    def __init__(self):
        self.df = None
        self.fig = None

    def load_data(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, "titanic.csv")
        try:
            self.df = pd.read_csv(file_path)
            print("Dataset loaded successfully!")
        except Exception as e:
            print(f"Error loading file: {e}")

    def check_loaded(self):
        if self.df is None:
            print("Please load the dataset first (Option 1)!")
            return False
        return True

    def explore_data(self):
        if not self.check_loaded():
            return
        print("\n== Explore Data ==")
        print("1. Display first 5 rows")
        print("2. Display last 5 rows")
        print("3. Display column names")
        print("4. Display shape & basic info")
        ch = input("Enter your choice: ").strip()
        if ch == "1":
            print(self.df.head())
        elif ch == "2":
            print(self.df.tail())
        elif ch == "3":
            print(list(self.df.columns))
        elif ch == "4":
            print("Shape:", self.df.shape)
            self.df.info()
        else:
            print("Invalid choice!")

    def clean_data(self):
        if not self.check_loaded():
            return
        print("\n== Handle Missing Data ==")
        print("1. Show missing values count")
        print("2. Fill missing Age with median & Embarked with mode")
        print("3. Drop rows with missing values")
        ch = input("Enter your choice: ").strip()
        if ch == "1":
            print(self.df.isnull().sum()[self.df.isnull().sum() > 0])
        elif ch == "2":
            self.df["Age"] = self.df["Age"].fillna(self.df["Age"].median())
            self.df["Embarked"] = self.df["Embarked"].fillna(self.df["Embarked"].mode()[0])
            print("Missing values filled successfully!")
        elif ch == "3":
            self.df.dropna(inplace=True)
            print("Rows with missing values dropped!")
        else:
            print("Invalid choice!")

    def analyze_data(self):
        if not self.check_loaded():
            return
        print("\n== Survival Analysis ==")
        print("1. Overall survival rate")
        print("2. Survival rate by Gender")
        print("3. Survival rate by Passenger Class")
        print("4. Summary statistics (describe)")
        ch = input("Enter your choice: ").strip()
        if ch == "1":
            print(f"Overall Survival Rate: {self.df['Survived'].mean() * 100:.2f}%")
        elif ch == "2":
            print((self.df.groupby("Sex")["Survived"].mean() * 100).round(2))
        elif ch == "3":
            print((self.df.groupby("Pclass")["Survived"].mean() * 100).round(2))
        elif ch == "4":
            print(self.df.describe())
        else:
            print("Invalid choice!")

    def visualize_data(self):
        if not self.check_loaded():
            return
        print("\n== Data Visualization ==")
        print("1. Survival Count by Gender")
        print("2. Survival Rate by Passenger Class")
        print("3. Age Distribution by Survival")
        print("4. Correlation Heatmap")
        print("5. Full Dashboard (All 4 plots)")
        ch = input("Enter your choice: ").strip()

        if ch == "1":
            self.fig, ax = plt.subplots(figsize=(7, 4))
            sns.countplot(data=self.df, x="Sex", hue="Survived", ax=ax, palette="Set2")
            ax.set_title("Survival Count by Gender")
            ax.legend(title="Survived", labels=["No (0)", "Yes (1)"])
        elif ch == "2":
            self.fig, ax = plt.subplots(figsize=(7, 4))
            sns.barplot(data=self.df, x="Pclass", y="Survived", ax=ax, palette="Blues_d", errorbar=None)
            ax.set_title("Survival Rate by Passenger Class")
        elif ch == "3":
            self.fig, ax = plt.subplots(figsize=(7, 4))
            sns.histplot(data=self.df, x="Age", hue="Survived", bins=10, kde=True, ax=ax, palette="coolwarm")
            ax.set_title("Age Distribution by Survival")
        elif ch == "4":
            self.fig, ax = plt.subplots(figsize=(7, 5))
            corr = self.df[["Survived", "Pclass", "Age", "SibSp", "Parch", "Fare"]].corr()
            sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=ax)
            ax.set_title("Feature Correlation Heatmap")
        elif ch == "5":
            self.fig, axes = plt.subplots(2, 2, figsize=(12, 9))
            self.fig.suptitle("Titanic Survival Analysis", fontsize=16, fontweight="bold")
            sns.countplot(data=self.df, x="Sex", hue="Survived", ax=axes[0, 0], palette="Set2")
            axes[0, 0].set_title("Survival Count by Gender")
            sns.barplot(data=self.df, x="Pclass", y="Survived", ax=axes[0, 1], palette="Blues_d", errorbar=None)
            axes[0, 1].set_title("Survival Rate by Passenger Class")
            sns.histplot(data=self.df, x="Age", hue="Survived", bins=10, kde=True, ax=axes[1, 0], palette="coolwarm")
            axes[1, 0].set_title("Age Distribution by Survival")
            corr = self.df[["Survived", "Pclass", "Age", "SibSp", "Parch", "Fare"]].corr()
            sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=axes[1, 1])
            axes[1, 1].set_title("Feature Correlation Heatmap")
        else:
            print("Invalid choice!")
            return

        plt.tight_layout()
        plt.show()
        print("Plot displayed successfully!")

    def save_plot(self):
        if self.fig is None:
            print("Please generate a plot first (Option 5)!")
            return
        name = input("Enter filename (e.g., titanic_plot.png): ").strip() or "titanic_plot.png"
        base_dir = os.path.dirname(os.path.abspath(__file__))
        save_path = os.path.join(base_dir, name)
        self.fig.savefig(save_path, dpi=150)
        print(f"Saved successfully as {save_path}")


app = TitanicAnalyzer()

while True:
    print("\n========== Titanic Survival Analysis ==========")
    print("1. Load Dataset")
    print("2. Explore Data")
    print("3. Handle Missing Data")
    print("4. Perform Survival Analysis")
    print("5. Data Visualization")
    print("6. Save Last Visualization")
    print("7. Exit")
    print("===============================================")
    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        app.load_data()
    elif choice == "2":
        app.explore_data()
    elif choice == "3":
        app.clean_data()
    elif choice == "4":
        app.analyze_data()
    elif choice == "5":
        app.visualize_data()
    elif choice == "6":
        app.save_plot()
    elif choice == "7":
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter 1 to 7.")
