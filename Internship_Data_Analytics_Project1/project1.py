import pandas as pd

# Load dataset
df = pd.read_excel("Dataset for Data Analytics.xlsx")

print("Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())


print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nColumn Names:")
print(df.columns)

df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


df.to_excel("cleaned_dataset.xlsx", index=False)

print("\nCleaned dataset saved successfully!")

print("\nDate Column Data Type:")
print(df["Date"].dtype)
df["Date"] = pd.to_datetime(df["Date"])
print("\nData Types:")
print(df.dtypes)
df["CalculatedPrice"] = df["Quantity"] * df["UnitPrice"]

print("\nPrice Validation:")
print(df[["Quantity","UnitPrice","TotalPrice","CalculatedPrice"]].head())
print("\nTop 5 Products:")
print(df["Product"].value_counts().head())
print("\nPayment Methods:")
print(df["PaymentMethod"].value_counts())
print("\nOrder Status:")
print(df["OrderStatus"].value_counts())
# Save cleaned dataset
df.to_excel("cleaned_dataset.xlsx", index=False)

print("\nCleaned dataset saved successfully!")