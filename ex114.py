import requests
try:
    response = requests.get("https://pudim.com.br")
except:
    print('\033[31mSite inacessível\033[m')
else:
    print('\033[32mSite acessível\033[m')