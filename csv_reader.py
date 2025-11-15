import pandas as pd

def csv_to_db(data):
    # FILTER ONLY THE COLUMNS THAT ARE NEEDED
    filtered_df = data[['User Id', 'First Name', 'Last Name', 'Sex', 'Date of birth']].copy()
    # CREATE THE Full Name COLUMN USING First Name and Last Name COLUMN
    filtered_df['Full Name'] = filtered_df['First Name'] + ' ' + filtered_df['Last Name']
    # REARRANGING THE COLUMNS
    filtered_df = filtered_df[['User Id', 'Full Name', 'Sex', 'Date of birth']]
    # CHANGING THE DATA TYPE OF COLUMN Date of birth TO MATCH THE DATABASE
    filtered_df['Date of birth'] = pd.to_datetime(filtered_df['Date of birth'], errors='coerce')
    return filtered_df