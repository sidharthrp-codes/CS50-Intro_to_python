import csv
import sys
import os
from PIL import Image, ImageOps


if len(sys.argv) < 3:
  sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
  sys.exit("Too many command-line arguments")

try:
    before,type= os.path.splitext(sys.argv[1])
    after,type2= os.path.splitext(sys.argv[2])

    valid_extensions = [".jpg", ".jpeg", ".png"]

    if type.lower() not in valid_extensions or type2.lower() not in valid_extensions:
        sys.exit("Invalid input or output")
    if type != type2:
        sys.exit("Input and output have different extensions")

    shirt=Image.open("shirt.png")
    photo=Image.open(sys.argv[1])
    size=shirt.size
    photo = ImageOps.fit(photo, size)


    photo.paste(shirt, shirt)
    photo.save(sys.argv[2])









except FileNotFoundError:
  sys.exit("Invalid input")




