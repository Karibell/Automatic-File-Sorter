# Automatic File Sorter

A Python script that automatically organizes files into folders based on their file extensions.

## Features

- Creates folders automatically if they don't exist.
- Sorts CSV, TXT, JPG, JPEG, and PNG files.
- Uses Python's os and shutil modules.


## Technologies Used

- Python 3

## Future Improvements


- Support PDF, DOCX, and XLSX files.
- Make extension matching case-insensitive.
- Use pathlib instead of string path concatenation.
- Replace multiple if statements with a dictionary lookup.
- Add logging.

## Before running the script
automatic file sorter/
│
├── as.csv
├── cake.jpeg
├── sunflower.jpg
├── file.tx

## After running the Script
automatic file sorter/
│
├── Automatic_file_sorter.py
├── csv files/
│   └── as.csv
├── text files/
│   └── file.txt
└── image files/
    └── cake.jepg
    └── sunflower.jepg