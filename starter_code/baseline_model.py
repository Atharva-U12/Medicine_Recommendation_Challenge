import pandas as pd

# Load dataset
df = pd.read_csv("/Users/sandeeputtekar/Desktop/MP6/data/test.csv")

# Simple baseline: return same medicine (no optimization)
def baseline_recommend(brand_name):
    result = df[df['brand_name'].str.lower() == brand_name.lower()]
    return result

if __name__ == "__main__":
    brand = input("Enter medicine name: ")
    output = baseline_recommend(brand)
    print(output.head())