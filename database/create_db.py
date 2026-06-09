from sqlalchemy import create_engine

engine = create_engine("sqlite:///database/mutualfund.db")

print("Database created successfully")