
from pathlib import Path

from data_ingestion import load_data
from data_preprocessing import preprocess


def run_pipeline():
    print("MLOPS DATA PIPELINE")

    print("\nStep 1: Loading dataset...")
    df = load_data()

    print("\nStep 2: Preprocessing dataset...")
    processed_df = preprocess(df)

    print("\nStep 3: Saving processed dataset...")

    project_path = Path(__file__).resolve().parent.parent
    output_folder = project_path / "output"

    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "processed_data.csv"

    processed_df.to_csv(output_file, index=False)

    print("\nPIPELINE COMPLETED SUCCESSFULLY")

    print("\nOriginal dataset shape:", df.shape)
    print("Processed dataset shape:", processed_df.shape)
    print("Processed file saved at:", output_file)


if __name__ == "__main__":
    run_pipeline()
