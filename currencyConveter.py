import requests

def currency_convet():
    current_curr = input('Enter the currency: ').upper()
    target_curr = input('Enter you target currency: ').upper()

    while True:
        try:
            amount = float(input("ENter the amout you have: "))
        except:
            print("Please enter a valid amount")
            continue

        if not amount > 0:
            print('Amount cannot be 0 sir')
            continue
        else:
            break

    #Fixer API
    api_key = f"https://api.apilayer.com/exchangerates_data/convert?to={target_curr}&from={current_curr}&amount={amount}"

    payload = {}
    headers= {
        "apikey": "CLq4VA7kvuwx3gPp0P669FaACWgyCH6f"
    }

    response = requests.request("GET", api_key, headers=headers, data = payload)

    status_code = response.status_code

    if status_code != 200:
         result = response.json()
         print('An error occurred here brother', str(result))
         quit()
    result = response.json()
    print('COnversion success:', str(result))



if __name__ == '__main__':
    currency_convet()