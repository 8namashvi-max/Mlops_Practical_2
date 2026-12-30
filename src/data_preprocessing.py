import pandas as pd
from pathlib import Path
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler


def preprocess(df):

    print("\nStarting preprocessing...")

    df = df.drop_duplicates()

    num = df.select_dtypes(include="number").columns
    cat = df.select_dtypes(include="object").columns

    ni = SimpleImputer(strategy="median")
    df[num] = ni.fit_transform(df[num])

    ci = SimpleImputer(strategy="most_frequent")
    df[cat] = ci.fit_transform(df[cat])

    df = pd.get_dummies(df, columns=cat, dtype=int)

    sc = StandardScaler()
    df[num] = sc.fit_transform(df[num])

    print("\nPreprocessing completed!")

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nDataset shape:")
    print(df.shape)

    print("\nMissing values:")
    print(df.isnull().sum().sum())

    return df


if __name__ == "__main__":

    path = Path(__file__).resolve().parent.parent

    file = path / "student-por.csv"
    data = pd.read_csv(file, sep=";")

    result = preprocess(data)