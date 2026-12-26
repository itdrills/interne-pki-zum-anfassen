import requests

antwort = requests.get("https://ca.internal:9000/health")
print(antwort.status_code, antwort.json())
