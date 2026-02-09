from bs4 import BeautifulSoup

with open("books.html", "r", encoding="utf-8") as file:
    html_content = file.read()


soup = BeautifulSoup(html_content, "html.parser")


book_cards = soup.find_all("div", class_="card")


for card in book_cards:
    title = card.find("h5", class_="book-title").get_text(strip=True)
    author = card.find("p", class_="book-author").get_text(strip=True)
    price_text = card.find("a", class_="btn").get_text(strip=True)


    price = price_text.replace("Buy for", "").strip()

    
    print(f"Book Title: {title}")
    print(f"Author Name: {author}")
    print(f"Price: {price}")
    print("-" * 30)
