import pandas as pd

def main():
    input_csv = "./final_tickets.csv"      # original file
    output_csv = "finalDataset.csv"    # new file

    columns_to_drop = ['clean_text','category_label','priority_label']


    df = pd.read_csv(input_csv)


    df = df.drop(columns=columns_to_drop, errors="ignore")

    df.to_csv(output_csv, index=False)

    print("CSV file created successfully:", output_csv)

if __name__ == "__main__":
    main()
