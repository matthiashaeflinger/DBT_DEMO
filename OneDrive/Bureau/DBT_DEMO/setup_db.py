import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy_utils import database_exists, create_database

# Paramètres de connexion
username = "root"
password = "root"
host = "localhost"
port = 3306
database = "my_dbt_db"

# Connexion à la base de données
DATABASE_URI = f'mysql+pymysql://{username}:{password}@{host}:{port}/{database}'
engine = create_engine(DATABASE_URI)

# Création de la base de données si elle n'existe pas
if not database_exists(engine.url):
    create_database(engine.url)

# Chargement des CSV dans MySQL
liste_tables = ["customers", "items", "orders", "products", "stores", "supplies"]

for table in liste_tables:
    csv_url = f"https://github.com/dbt-labs/jaffle-shop-data/raw/refs/heads/main/jaffle-data/raw_{table}.csv"
    df = pd.read_csv(csv_url)
    df.to_sql(f"raw_{table}", engine, if_exists="replace", index=False)
    print(f"Table raw_{table} créée ✅")

print("Terminé !")