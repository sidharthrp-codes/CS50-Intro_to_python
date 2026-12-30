import requests
import sys


try:
    if len(sys.argv) == 1:
        print("Missing command-line argument")
        sys.exit(1)
    elif len(sys.argv)==2:
        n=float(sys.argv[1])


        url = "https://rest.coincap.io/v3/assets/bitcoin?apiKey=afc4ca67745c2c26e7a7aaeb996a0907cb9ac938e749f9e70ee473c62559fddc"
        response = requests.get(url)
        a = response.json()
        #print(a["data"]["priceUsd"])
        price = float(a["data"]["priceUsd"])
        amount=price*n
        print(f"${amount:,.4f}")
    else:
        sys.exit(0)



except ValueError:
    print("Command-line argument is not a number")
    sys.exit(1)
except requests.RequestException:
    pass
