n=input("Greeting:").strip().lower()
if n=="hello" or n=="hello, newman":
    print("$0")
if n=="hey" or n=="how you doing?" or n=="how's it going?":
    print("$20")
if n=="what's happening?" or n=="what's up?":
    print("$100")
else:
    print("enter a valid greeting")
