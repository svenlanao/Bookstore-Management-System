from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Informationen zur Datenbankverbindung in Amazon RDS
"""
DB_HOST = 'sven-book.cpqkkoc6ozl6.us-west-2.rds.amazonaws.com'
DB_USER = 'postgres'
DB_PASS = 'DeMo2024$'
DB_PORT = '5432'
DB_NAME = 'postgres'
"""

DB_HOST = 'localhost'
DB_USER = 'postgres'
DB_PASS = '12345'
DB_PORT = '5432'
DB_NAME = 'projekt'

# Erstellung der Verbindungs-URL für SQLAlchemy
DATABASE_URL = f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}'

# SQLAlchemy-Konfiguration
engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

