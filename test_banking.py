import requests

get_url = "http://127.0.0.1:5001/api/accounts/101/balance"
post_url = "http://127.0.0.1:5001/api/accounts"
headers = {
    "Authorization": "Bearer demo-token-123"
}

response = requests.get(get_url, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:
    data = response.json()

    print("Account ID:", data["account_id"])
    print("Balance:", data["balance"])
    print("Currency:", data["currency"])

    assert data["balance"] == 50000
    print("BALANCE API TEST PASSED")
else:
    print("BALANCE API TEST FAILED")



data = {"account_id":"102","balance":55000,"currency":"INR"

}    

response = requests.post(post_url,json=data, headers=headers)
print("Status_code",response.status_code)
print("Response:",response.text)
if response.status_code == 201:
    data = response.json()

    print("ACCOUNT_NO:",data["account_id"])
    print("BALANCE:",data["balance"])
    print("CURRENCY:",data["currency"])
    assert data["balance"] > 50000
    print("API TEST PASSED")
else:
    print("API TEST FAILED")        