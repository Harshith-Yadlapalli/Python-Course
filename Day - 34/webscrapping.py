from bs4 import BeautifulSoup
import requests
pro="camera"
url="https://www.amazon.in/s?k="+pro
print(url)
print()
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Referer": "https://google.com"
}
res=requests.get(url,headers=headers)
print(res)
print()
print()
# print(res.text)
# print()
# print()
con=BeautifulSoup(res.text,"html.parser")
# print(con)

code=con.find_all("div",{"class":"sg-col-inner"})
print(code)