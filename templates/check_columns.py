import pandas as pd

# Check Fake.csv columns
fake_df = pd.read_csv('Fake.csv')
print("Fake.csv columns:", list(fake_df.columns))
print("Fake.csv first row:")
print(fake_df.head(1))

print("\n" + "="*50 + "\n")

# Check True.csv columns
true_df = pd.read_csv('True.csv')
print("True.csv columns:", list(true_df.columns))
print("True.csv first row:")
print(true_df.head(1))
