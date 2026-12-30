
import pandas as pd


def load_data():

    # Load the dataset
    df = pd.read_csv("student-por.csv", sep=";")

    print("Dataset loaded successfully!")

    print("\nFirst five rows:")
    print(df.head())

    print("\nDataset shape:")
    print(df.shape)

    print("\nDataset information:")
    df.info()

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate records:")
    print(df.duplicated().sum())

    return df


if __name__ == "__main__":
    data = load_data()
