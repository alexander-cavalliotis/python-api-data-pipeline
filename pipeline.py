import requests
from main import SessionLocal, ItemModel, Base, engine

# Ensure tables exist
Base.metadata.create_all(bind=engine)

def fetch_and_clean_data():
    print("Fetching data from public API...")
    url = "https://fakestoreapi.com/products"
    response = requests.get(url)
    
    if response.status_code != 200:
        print("Failed to fetch data!")
        return
    
    raw_data = response.json()
    db = SessionLocal()
    
    count = 0
    for item in raw_data:
        # Data cleaning: Ensure valid price and title
        title = item.get("title", "").strip()
        price = float(item.get("price", 0.0))
        category = item.get("category", "general")
        
        if title and price > 0:
            db_item = ItemModel(title=title, price=price, category=category)
            db.add(db_item)
            count += 1
            
    db.commit()
    db.close()
    print(f"Successfully processed and stored {count} items into SQLite database.")

if __name__ == "__main__":
    fetch_and_clean_data()