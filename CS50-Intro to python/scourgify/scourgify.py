import csv
import sys

if len(sys.argv) < 3:
  sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
  sys.exit("Too many command-line arguments")

try:
  with open(sys.argv[1], mode="r", newline="") as r_file, open(
      sys.argv[2], mode="w", newline=""
  ) as w_file:
    reader = csv.DictReader(r_file)
    writer = csv.DictWriter(w_file, fieldnames=["first", "last", "house"])
    writer.writeheader()

    for row in reader:
      last_name, first_name = row["name"].split(",")
      writer.writerow({
          "first": first_name.strip(),
          "last": last_name.strip(),
          "house": row["house"],
      })

except FileNotFoundError:
  sys.exit(f"Could not read {sys.argv[1]}")




