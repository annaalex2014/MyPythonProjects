google_url = "https://google.com"
age = 32
coffee_price = 100.5
open_page = True
print(google_url)
print(age)
print(coffee_price)
print(open_page)

def say_hello():
    print("Hello, world!")
say_hello()

def open_site(url):
    print(f"Opening site: {url}")
open_site(google_url)

if open_page:
    print("Страница открыта")
else:
    print("Страница не открыта")