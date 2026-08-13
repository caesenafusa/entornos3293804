import requests
url='https://httpbin.io/'
r = requests.get(url)
print(r.status_code)
print(r)
print(r.headers['content-type'])
print(r.headers['Date'])
print(r.headers)