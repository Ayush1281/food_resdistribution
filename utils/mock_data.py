from backend.services import create_donation
from backend.models import Donation
from datetime import datetime, timedelta

def seed_database():
    """Seeds the in-memory store with sample data."""
    donations = [
        Donation(donor_id="1", donor_name="City Bakery", food_name="Fresh Baguettes", food_category="Bakery", quantity_kg=15.0, expiry_time=datetime.now() + timedelta(hours=2), latitude=3.1390, longitude=101.6869),
        Donation(donor_id="2", donor_name="Fresh Supermarket", food_name="Vegetable Mix", food_category="Produce", quantity_kg=50.0, expiry_time=datetime.now() + timedelta(hours=8), latitude=3.1410, longitude=101.6900),
    ]
    for d in donations:
        create_donation(d)

if __name__ == "__main__":
    seed_database()
