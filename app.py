from scrapper import scrape_data
from database import create_db, insert_data

create_db()
data = scrape_data()
insert_data(data)

print("Data saved successfully")
