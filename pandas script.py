import pandas as pd
from pandasql import sqldf

pd.set_option("display.max_column",None)
pd.set_option("display.max_row",None)
pd.set_option("display.width", 10000)


# df = pd.read_csv(r"C:\Users\vinay\Desktop\python script\employee_details_ src.csv")
# print(df)


def read_files(path):
    df = None
    if path.endswith("csv"):
     df = pd.read_csv(path)
    elif path.endswith("xlsx"):
     df = pd.read_excel(path)
    elif path.endswith("parquet"):
     df=pd.read_parquet(path)
    else:
        print("give valid file format")

    return df
# passing parameters in input
def count_check(src_df,tgt_df):
    src_count = src_df.shape[0]
    print("scr_count:",src_count)
    tgt_count = tgt_df.shape[0]
    print("target_count:",tgt_count)
    if src_count == tgt_count:
        print("records are matched")
    else:
        print("records are not matched")
        return src_count,tgt_count
# finding the duplicate
def duplicate_check(tgt_df,key_column):
    col =",".join([f"{col.strip()}" for col in key_column.split(",")])
    duplicate = sqldf(f"select {col},count(*) from tgt_df group by {col} having count(*)>1")
    if duplicate.empty:
        print("no duplicate records found")
    else:
        print("duplicate records are found")

# Finding the null values

def null_check(tgt_df):
    column_wise_null=tgt_df.isnull().sum()
    print("column_wise_null",column_wise_null)
    table_wise_null=tgt_df.isnull().sum().sum()
    print("table_wise_null",table_wise_null)

# finding column mapping instead of minus query we use reserve keyword as 'except'

def column_mapping(src_df,tgt_df):
    src_minus_tgt=sqldf("""select * from src_df except select * from tgt_df""")
    tgt_minus_df=sqldf("""select * from tgt_df except select * from src_df""")
    failed=pd.concat([src_minus_tgt,tgt_minus_df])
    if failed.empty:
        print("No mismatched records")
    else:
        print("mismatched records found",failed.head(5))

#     Main program " passing arguments in output"
# reading text file
text_file = pd.read_excel(r"C:\Users\vinay\Desktop\text_file.xlsx")
print(text_file)  # by this we get excel sheet files paths only
 # for reading individual columns in each row
for index, row in text_file.iterrows():
    print("source_path:", row["source_path"])
    print("target_path:", row["target_path"])

    # Reading the source file
    print("reading the source files")
    src_df = read_files(row["source_path"])
    print(src_df)

    # Reading the target file
    print("reading the target files")
    tgt_df = read_files(row["target_path"])
    print(tgt_df)

    # record count check passing arguments in output
    count_check(src_df = src_df, tgt_df=tgt_df)

    #duplicate check
    duplicate_check(tgt_df= tgt_df, key_column=row['key_column'])

    #null check
    null_check(tgt_df=tgt_df)

    #column mapping
    column_mapping(src_df=src_df, tgt_df=tgt_df)