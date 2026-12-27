import numpy as np

class DataAnalytics:
    project_name = "NumPy Analyzer"

    def __init__(self):
        self._arr = None

    def _has_array(self):
        if self._arr is None:
            print("Create an array first (Option 1).")
            return False
        return True

    @classmethod
    def welcome(cls):
        print(f"Welcome to the {cls.project_name}!\n" + "=" * 32)

    @staticmethod
    def get_nums(prompt):
        return [float(x) if '.' in x else int(x) for x in input(prompt).split()]

    def create_array(self):
        print("\nSelect the type of array to create:")
        print("1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")
        t = input("Enter your choice: ")
        shape = tuple(int(input(f"Enter {dim}: ")) for dim in
                      (["size"] if t == '1' else ["rows", "cols"] if t == '2' else ["depth", "rows", "cols"]))
        nums = self.get_nums(f"Enter {np.prod(shape)} elements (space-separated): ")
        self._arr = np.array(nums).reshape(shape)
        print("\nArray created:\n", self._arr)

        print("\nChoose an operation:")
        print("1. Indexing")
        print("2. Slicing")
        print("3. Back")
        op = input("Enter your choice: ")
        if op == '1':
            idx = tuple(int(x) for x in input("Enter index/indices (space-separated): ").split())
            print("Element:", self._arr[idx])
        elif op == '2':
            slices = tuple(slice(*map(int, input(f"Dim {i+1} range (start:end): ").split(':')))
                           for i in range(self._arr.ndim))
            print("Sliced Array:\n", self._arr[slices])

    def math_ops(self):
        if not self._has_array(): return
        print("\nChoose a mathematical operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Dot/Matrix Product (2D)")
        ch = input("Enter your choice: ")
        if ch in ('1', '2', '3', '4'):
            arr2 = np.array(self.get_nums(f"Enter {self._arr.size} elements: ")).reshape(self._arr.shape)
            ops = {'1': np.add, '2': np.subtract, '3': np.multiply, '4': np.divide}
            print("Result:\n", ops[ch](self._arr, arr2))
        elif ch == '5' and self._arr.ndim == 2:
            r, c = int(input("Rows for 2nd matrix: ")), int(input("Cols for 2nd matrix: "))
            arr2 = np.array(self.get_nums(f"Enter {r*c} elements: ")).reshape(r, c)
            print("Dot / Matrix Product:\n", np.dot(self._arr, arr2))
        else:
            print("Invalid choice or array is not 2D.")

    def combine_split(self):
        if not self._has_array(): return
        print("\nChoose an option:")
        print("1. Combine Arrays")
        print("2. Split Array")
        ch = input("Enter your choice: ")
        if ch == '1':
            arr2 = np.array(self.get_nums(f"Enter {self._arr.size} elements: ")).reshape(self._arr.shape)
            res = np.concatenate((self._arr, arr2)) if self._arr.ndim == 1 else np.vstack((self._arr, arr2))
            print("Combined:\n", res)
        elif ch == '2':
            parts = np.array_split(self._arr, int(input("Number of splits: ")))
            for i, p in enumerate(parts, 1):
                print(f"Part {i}:\n{p}")

    def search_sort_filter(self):
        if not self._has_array(): return
        print("\nChoose an option:")
        print("1. Search a value")
        print("2. Sort the array")
        print("3. Filter values")
        ch = input("Enter your choice: ")
        if ch == '1':
            val = float(input("Value to search: "))
            print("Found at:", list(zip(*np.where(self._arr == val))))
        elif ch == '2':
            desc = input("1. Ascending  2. Descending: ") == '2'
            s = np.sort(self._arr)
            print("Sorted:\n", s[..., ::-1] if desc else s)
        elif ch == '3':
            cond = input("Condition (1: >, 2: <, 3: ==): ")
            val = float(input("Value: "))
            res = self._arr[self._arr > val] if cond == '1' else self._arr[self._arr < val] if cond == '2' else self._arr[self._arr == val]
            print("Filtered:", res)

    def stats(self):
        if not self._has_array(): return
        print("\nChoose an aggregate/statistical operation:")
        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Min/Max")
        print("7. Percentile")
        print("8. Correlation")
        ch = input("Enter your choice: ")
        a = self._arr
        actions = {
            '1': lambda: np.sum(a),
            '2': lambda: np.mean(a),
            '3': lambda: np.median(a),
            '4': lambda: np.std(a),
            '5': lambda: np.var(a),
            '6': lambda: f"Min: {np.min(a)}, Max: {np.max(a)}",
            '7': lambda: np.percentile(a, float(input("Percentile (0-100): "))),
            '8': lambda: np.corrcoef(a.flatten(), self.get_nums(f"Enter {a.size} elements: "))
        }
        if ch in actions:
            print("Result:\n", actions[ch]())


def main():
    app = DataAnalytics()
    DataAnalytics.welcome()
    menu = {
        '1': app.create_array, '2': app.math_ops, '3': app.combine_split,
        '4': app.search_sort_filter, '5': app.stats
    }
    while True:
        print("\nChoose an option:")
        print("1. Create Array")
        print("2. Math Ops")
        print("3. Combine/Split")
        print("4. Search/Sort/Filter")
        print("5. Stats")
        print("6. Exit")
        ch = input("Enter your choice: ")
        if ch == '6':
            print("Thank you for using the NumPy Analyzer! Goodbye!")
            break
        menu.get(ch, lambda: print("Invalid choice!"))()


if __name__ == "__main__":
    main()
