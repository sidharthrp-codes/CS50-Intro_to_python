import sys

if len(sys.argv)==1:
    sys.exit("Too few command-line arguments")
elif len(sys.argv)>2:
    sys.exit("Too many command-line arguments")
else:
   try:
      file_name=sys.argv[1]
      if not file_name.endswith(".py"):
          sys.exit("Not a Python file")
      with open(file_name,"r") as file:
          contents=file.readlines()

          count=0
          for i in contents:
              if not i.strip().startswith("#") and not i.strip().startswith("\n") and not i.isspace():
                   count=count+1
          print(count)





   except FileNotFoundError:
        sys.exit("File does not exist")


