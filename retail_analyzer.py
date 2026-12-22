import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

class RetailAnalyzer:

    def __init__(self):
        self.data = None

    
    def load_data(self, file_path):

        try:
            self.data = pd.read_csv(file_path)

            print("\nFile Loaded Successfully!")

            
            self.data = self.data.dropna()

           
            self.data['Date'] = pd.to_datetime(self.data['Date'])

            print(self.data.head())

        except FileNotFoundError:
            print("File not found!")

        except Exception as e:
            print("Error:", e)

    
    def calculate_metrics(self):

        if self.data is None:
            print("Please load data first!")
            return

        total_sales = self.data['Total Sales'].sum()

        average_sales = self.data['Total Sales'].mean()

        popular_product = self.data.groupby('Product')['Quantity Sold'].sum().idxmax()

        print("\n----- SALES REPORT -----")

        print("Total Sales:", total_sales)

        print("Average Sales:", average_sales)

        print("Popular Product:", popular_product)

        
        sales_array = np.array(self.data['Total Sales'])

        print("Maximum Sales:", np.max(sales_array))

        print("Minimum Sales:", np.min(sales_array))

   
    def filter_data(self):

        if self.data is None:
            print("Load data first!")
            return

        print("\n1. Filter by Category")
        print("2. Filter by Date")

        choice = input("Enter choice: ")

        if choice == '1':

            category = input("Enter category: ")

            result = self.data[
                self.data['Category'].str.lower() == category.lower()
            ]

            print(result)

        elif choice == '2':

            start = input("Enter start date (YYYY-MM-DD): ")

            end = input("Enter end date (YYYY-MM-DD): ")

            result = self.data[
                (self.data['Date'] >= start) &
                (self.data['Date'] <= end)
            ]

            print(result)

        else:
            print("Invalid choice!")

  
    def display_summary(self):

        if self.data is None:
            print("Load data first!")
            return

        print("\n----- DATA SUMMARY -----")

        print(self.data.describe())

        print("\nSales By Category:")

        print(self.data.groupby('Category')['Total Sales'].sum())

        print("\nSales By Product:")

        print(self.data.groupby('Product')['Total Sales'].sum())

    
    def visualize_data(self):

        if self.data is None:
            print("Load data first!")
            return

        
        category_sales = self.data.groupby('Category')['Total Sales'].sum()

        plt.figure(figsize=(7, 5))

        category_sales.plot(kind='bar')

        plt.title("Sales By Category")

        plt.xlabel("Category")

        plt.ylabel("Total Sales")

        plt.tight_layout()

        plt.show()

      
        date_sales = self.data.groupby( 'Date' )['Total Sales'].sum()

        plt.figure(figsize=(7, 5))

        date_sales.plot(kind='line', marker='o')

        plt.title("Sales Trend Over Time")

        plt.xlabel("Date")

        plt.ylabel("Total Sales")

        plt.xticks(rotation=45)

        plt.tight_layout()

        plt.show()

        # Heatmap
        plt.figure(figsize=(6, 4))

        correlation = self.data[['Price', 'Quantity Sold']].corr()

        sns.heatmap(
            correlation,
            annot=True,
            cmap='coolwarm'
        )

        plt.title("Price and Quantity Correlation")

        plt.tight_layout()

        plt.show()



analyzer = RetailAnalyzer()

while True:

    print("\n=== RETAIL SALES DATA ANALYZER ===")

    print("1. Load CSV File")

    print("2. Calculate Sales Metrics")

    print("3. Filter Data")

    print("4. Display Summary")

    print("5. Visualize Data")

    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == '1':

        file = input("Enter CSV file name: ")

        analyzer.load_data(file)

    elif choice == '2':

        analyzer.calculate_metrics()

    elif choice == '3':

        analyzer.filter_data()

    elif choice == '4':

        analyzer.display_summary()

    elif choice == '5':

        analyzer.visualize_data()

    elif choice == '6':

        print("Thank You!")

        break

    else:

        print("Invalid Choice! Try Again.")