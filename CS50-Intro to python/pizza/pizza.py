import sys
import csv
from tabulate import tabulate



if len(sys.argv)==1:
    sys.exit("Too few command-line arguments")
elif len(sys.argv)>2:
    sys.exit("Too many command-line arguments")
else:
   try:
      file_name=sys.argv[1]
      if not file_name.endswith(".csv"):
          sys.exit("Not a CSV file")

      with open(file_name, mode="r",) as file:
        reader = csv.DictReader(file)
        print(tabulate(reader, headers="keys", tablefmt="grid"))




   except FileNotFoundError:
        sys.exit("File does not exist")


