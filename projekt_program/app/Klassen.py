from sqlalchemy import Column, Integer, String, SmallInteger, BigInteger, Numeric, Date, ForeignKey
from sqlalchemy.orm import relationship
from DB_verbindung import Base
import tkinter as tk
from tkinter import ttk

# Erstellung der Superklasse
class Tabelle(Base):
    __abstract__ = True
    id = Column(Integer, primary_key=True) # Primärschlüssel
    name = Column(String, nullable=False) # Name-Spalte
    
    def __init__(self, id, name):
        self.id = id
        self.name = name

# Klasse für die Tabelle tbl_autor
class Autor(Tabelle):
    __tablename__ = 'tbl_autor' # Tabellennamen festlegen
    id = Column('autor_id', Integer, primary_key=True)
    name = Column(String(30), nullable=False)
    nationalitat = Column(String(30))
    genre_id = Column(SmallInteger, ForeignKey('tbl_genre.genre_id'))
    genre = relationship('Genre', backref='autoren') # Beziehung zur Genre-Tabelle
    #
    def __init__(self, autor_id, name, nationalitat, genre_id):
        super().__init__(autor_id, name)
        self.nationalitat = nationalitat
        self.genre_id = genre_id

# Klasse für die Tabelle tbl_buch
class Buch(Tabelle):
    __tablename__ = 'tbl_buch'
    id = Column('buch_id', Integer, primary_key=True)
    name = Column('titel', String(80)) # Titel-Spalte
    isbn = Column(BigInteger)
    subgen_id = Column(SmallInteger, ForeignKey('tbl_subgenre.subgen_id'))
    verlag = Column(String(40))
    veroffentlichungsdatum = Column(Date)
    preis = Column(Numeric(precision=4, scale=2))
    subgenre = relationship('Subgenre', backref='bucher', lazy=True) # Beziehung zur Tabelle tbl_subgenre

    def __init__(self, buch_id, isbn, titel, subgen_id, verlag, veroffentlichungsdatum, preis, subgenre):
        super().__init__(buch_id, titel)
        self.isbn = isbn
        self.subgen_id = subgen_id
        self.verlag = verlag
        self.veroffentlichungsdatum = veroffentlichungsdatum
        self.preis = preis
        
    # Gibt die zugehörige Subgenre-Instanzen des Buchs zurück
    def add_genre(self):
        return self.subgenre
    
# Klasse für die Tabelle tbl_genre
class Genre(Tabelle):
    __tablename__ = 'tbl_genre'
    id = Column('genre_id', Integer, primary_key=True)
    name = Column('genre', String(25))

    def __init__(self, genre_id, name):
        super().__init__(genre_id, name)

# Klasse für die Tabelle tbl_subgenre
class Subgenre(Tabelle):
    __tablename__ = 'tbl_subgenre'
    id = Column('subgen_id', Integer, primary_key=True)
    name = Column('subgenre', String(25))
    genre_id = Column(Integer, ForeignKey('tbl_genre.genre_id'))
    genre = relationship('Genre', backref='subgenres')

    def __init__(self, subgen_id, subgenre, genre_id):
        super().__init__(subgen_id, subgenre)
        self.genre_id = genre_id

# Tkinter Frame zur Darstellung einer Tabelle        
class CTktable(tk.Frame):
    def __init__(self, parent, headers, daten):
        super().__init__(parent)
        self.headers = headers
        self.daten = daten
        self.table = ttk.Treeview(self, columns=headers, show="headings", selectmode="browse")
        
        # Spaltenüberschriften festlegen
        for header in headers:
            self.table.heading(header, text=header)
        
        # Daten in die Tabelle einfügen
        for row in daten:
            self.table.insert("", "end", values=row)
        
        # Tabelle im Frame packen
        self.table.pack(fill="both", expand=True)