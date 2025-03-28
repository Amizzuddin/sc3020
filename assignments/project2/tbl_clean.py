import os

def tbl_to_csv(filepath):
    """Converts a .tbl file to .csv and removes trailing '|'."""
    with open(filepath, 'r') as infile, open(filepath.replace('.tbl', '.csv'), 'w') as outfile:
        for line in infile:
            cleaned_line = line.rstrip('|\n') + '\n'  # Remove trailing '|' and newline, then add newline back
            outfile.write(cleaned_line)

# Get all .tbl files in the current working directory.
for filename in os.listdir():
    if filename.endswith('.tbl'):
        tbl_to_csv(filename)