import pandas as pd

import sys

def main():
    input1_path = sys.argv[1]
    input2_path = sys.argv[2]
    output_path = sys.argv[3]

    df_contact = pd.read_csv(input1_path)
    df_other = pd.read_csv(input2_path)

    merged_df = pd.merge(
        left=df_contact,
        right=df_other,
        left_on="respondent_id",
        right_on="id",
        how="inner"
    )

    merged_df = merged_df.drop(columns=["id"])

    cleaned_df = merged_df.dropna()

    cleaned_df = cleaned_df[~cleaned_df['job'].str.contains('insurance', case=False, na=False)]

    cleaned_df.to_csv(output_path, index=False)

    rows = cleaned_df.shape[0]
    cols = cleaned_df.shape[1]
    print(f"The shape of the output file '{output_path}' ：{rows} rows, {cols} cols")


if __name__ == "__main__":
    main()