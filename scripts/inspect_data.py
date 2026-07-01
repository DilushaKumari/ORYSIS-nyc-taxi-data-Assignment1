import pandas as pd


# --------------------------------------------------------
# Read Parquet File
# --------------------------------------------------------
df = pd.read_parquet("data/yellow_tripdata_2023-02.parquet")


# --------------------------------------------------------
# Basic Information
# --------------------------------------------------------
print("=" * 80)
print("FIRST 5 ROWS")
print("=" * 80)
print(df.head())

print("\n" + "=" * 80)
print("DATA SHAPE")
print("=" * 80)
print(df.shape)

print("\n" + "=" * 80)
print("DATA COLUMNS")
print("=" * 80)
print(df.columns.tolist())

print("\n" + "=" * 80)
print("DATA TYPES")
print("=" * 80)
print(df.info())


# --------------------------------------------------------
# Missing Values
# --------------------------------------------------------
print("\n" + "=" * 80)
print("MISSING VALUES")
print("=" * 80)
print(df.isnull().sum())


# --------------------------------------------------------
# Numeric Summary
# --------------------------------------------------------
print("\n" + "=" * 80)
print("NUMERIC SUMMARY")
print("=" * 80)
print(df.describe())


# --------------------------------------------------------
# Unique Values (Dimension Candidates)
# --------------------------------------------------------
print("\n" + "=" * 80)
print("UNIQUE VALUES")
print("=" * 80)

for column in ["VendorID",
               "payment_type",
               "RatecodeID",
               "store_and_fwd_flag"]:
    print(f"\n{column}")
    print(df[column].unique())


# --------------------------------------------------------
# Maximum Decimal Places
# --------------------------------------------------------
def max_decimal_places(series):
    """Return maximum decimal places in a numeric column."""

    series = series.dropna()

    if series.empty:
        return 0

    return (
        series.astype(str)
              .apply(lambda x: len(x.split(".")[1]) if "." in x else 0)
              .max()
    )


# print("\n" + "=" * 80)
# print("MAXIMUM DECIMAL PLACES")
# print("=" * 80)

# float_columns = df.select_dtypes(include=["float64"]).columns

# for column in float_columns:
#     print(f"{column:<30} : {max_decimal_places(df[column])}")


# --------------------------------------------------------
# Maximum String Length
# --------------------------------------------------------
# print("\n" + "=" * 80)
# print("MAXIMUM STRING LENGTH")
# print("=" * 80)

# string_columns = df.select_dtypes(include=["object"]).columns

# for column in string_columns:
#     max_length = df[column].dropna().astype(str).str.len().max()
#     print(f"{column:<30} : {max_length}")


# --------------------------------------------------------
# Export Sample Data
# --------------------------------------------------------
df.head(1000).to_excel(
    "data/yellow_tripdata_2023-01_sample.xlsx",
    index=False
)

print(df["store_and_fwd_flag"].isnull().sum())

print("\nExcel file created successfully!")