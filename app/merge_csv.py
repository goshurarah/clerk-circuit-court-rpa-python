import os
import glob
import pandas as pd


def merge_case_files(input_folder="data", output_file="data/cases_merged.csv"):
    # Find all case CSV files
    all_files = glob.glob(os.path.join(input_folder, "cases_*.csv"))
    all_files.sort()  # optional: ensure consistent order

    # Read and concatenate
    df_list = [pd.read_csv(file) for file in all_files]
    merged_df = pd.concat(df_list, ignore_index=True)

    # Save to single CSV
    merged_df.to_csv(output_file, index=False, encoding="utf-8")
    print(f"Merged {len(all_files)} files into {output_file}")


merge_case_files()
