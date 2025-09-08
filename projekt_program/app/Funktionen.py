from sqlalchemy.orm import joinedload
from Klassen import Autor, Buch, Subgenre
from customtkinter import CTk, CTkFrame, CTkButton, CTkComboBox, CTkLabel
from DB_verbindung import SessionLocal
import tkinter as tk
from tkinter import ttk, StringVar

# Funktion zur Anzeige der Daten der Klasse Autor
def autoren_anzeigen():
    
    # Verbindung zur Datenbank herstellen und alle Autoren abfragen
    db = SessionLocal()
    autoren = db.query(Autor).all()
    db.close()
    
    # Neues Fenster für die Autoreninformationen erstellen
    window_autoren = CTk()
    window_autoren.title = "Informationen zu Autoren"
    window_autoren.geometry("700x450") # Größe des Fensters festlegen
    window_autoren.resizable(False, False) # Fenstergröße nicht veränderbar machen
    
    # Tabellenüberschriften und Daten vorbereiten
    headers = ["Name", "Nationalität"]
    daten = [[autor.name, autor.nationalitat] for autor in autoren]
    
    # Frame für die Tabelle erstellen
    frame = CTkFrame(window_autoren)
    frame.pack(fill="both", expand=True, pady=(10, 160))
    
    # Treeview-Tabelle erstellen und konfigurieren
    tree = ttk.Treeview(frame, columns=headers, show="headings", style="Custom.Treeview")
    for header in headers:
        tree.heading(header, text=header, anchor=tk.CENTER)
        tree.column(header, anchor=tk.CENTER)
    for row in daten:
        tree.insert("", tk.END, values=row)
    tree.pack(fill="both", expand=True, padx=10, pady=10)
    
    # Funktion zur Filterung nach Nationalität
    def nach_nationalität_filtern(daten, nationalitat):
        if nationalitat == "Wähle eine Option":
            return daten
        return [autor for autor in daten if autor[1] == nationalitat]
    
    # Funktion zur alphabetischen Sortierung
    def nach_alphabet_sortieren(daten, order):
        if order == "Wähle eine Option":
            return daten
        elif order == "Aufsteigend":
            return sorted(daten, key=lambda x: x[0])
        elif order == "Absteigend":
            return sorted(daten, key=lambda x: x[0], reverse=True)
        return daten
    
    # Funktion zur Anwendung der Filter
    def anwenden_filters():
        gefilterte_daten = daten[:]
        selected_nationalitat = nationalitat_combobox.get()
        if selected_nationalitat and selected_nationalitat != "Wähle eine Option":
            gefilterte_daten = nach_nationalität_filtern(gefilterte_daten, selected_nationalitat)
        
        selected_sort = sort_combobox.get()
        if selected_sort and selected_sort != "Wähle eine Option":
            gefilterte_daten = nach_alphabet_sortieren(gefilterte_daten, selected_sort)
        aktualisiere_tabelle(gefilterte_daten) # Aktualisiert die Tabelle mit den gefilterten Daten
    
    # Funktion zur Aktualisierung der Tabelle
    def aktualisiere_tabelle(neue_daten):
        for row in tree.get_children():
            tree.delete(row)
        for row in neue_daten:
            tree.insert("", tk.END, values=row)
    
    # Funktion zur Wiederherstellung der ursprünglichen Daten
    def restore_filtern():
        for item in tree.get_children():
            tree.delete(item)
        for autor in daten:
            tree.insert("", tk.END, values=autor)
        nationalitat_combobox.set("Wähle eine Option")
        sort_default.set("Wähle eine Option")
        sort_default.set("Wähle eine Option")
    
    # Liste der Nationalitäten erstellen und sortieren
    nationalitaten = list(set([autor.nationalitat for autor in autoren]))
    nationalitaten.sort()
    
    # Combobox für die Nationalitäten erstellen
    nationalitat_default = StringVar(value="Wähle eine Option") # Standardwert für die Combobox
    nationalitat_combobox = CTkComboBox(window_autoren, values=nationalitaten, width=200, height=35, fg_color="white", border_color="blue", text_color="black", dropdown_fg_color="white", dropdown_text_color="black", button_color="blue", variable=nationalitat_default) # Konfiguration des Combobox
    nationalitat_combobox.set("Wähle eine Option")
    nationalitat_combobox.place(x=450, y=350)

    # Combobox für die Sortierung erstellen
    sort_default = StringVar(value="Wähle eine Option")
    sort_combobox = CTkComboBox(window_autoren, values=["Aufsteigend", "Absteigend"], width=200, height=35, fg_color="white", border_color="blue", text_color="black", dropdown_fg_color="white", dropdown_text_color="black", button_color="blue", variable=sort_default)
    sort_combobox.set("Wähle eine Option")
    sort_combobox.place(x=35, y=350) # Positionierung des Combobox

    # Button zur Wiederherstellung der ursprünglichen Daten erstellen
    restore = CTkButton(window_autoren, text="Wiederherstellen" , command=restore_filtern)
    restore.place(x=270, y=400)
    
    # Label für den Nationalitätenfilter erstellen
    nationalitat_label = CTkLabel(window_autoren, text="Filter nach Nationalität", text_color="Blue", font=("arial", 20))
    nationalitat_label.place(x=450, y=310)
    
    # Label für die Sortierung erstellen
    sort_label = CTkLabel(window_autoren, text="Alphabetisch sortieren", text_color="Blue", font=("arial", 20))
    sort_label.place(x=35, y=310)
    
    # Button zur Anwendung der Filter erstellen
    filtern_button = CTkButton(window_autoren, text="Anwenden", command=anwenden_filters, width=160, height=40, font=("Arial", 22))
    filtern_button.place(x=260, y=350)
    
    # Hauptschleife für das Fenster starten
    window_autoren.mainloop()

# Funktion zur Anzeige der Daten der Klasse Buch
def bucher_anzeigen():
    
    # Verbindung zur Datenbank herstellen und alle Autoren abfragen
    db = SessionLocal()
    bucher = db.query(Buch).options(joinedload(Buch.subgenre).joinedload(Subgenre.genre)).all()
    db.close()
    
    # Neues Fenster für die Bucherninformationen erstellen
    window_bucher = CTk()
    window_bucher.title = "Informationen zu Bucher"
    window_bucher.geometry("1400x700")
    window_bucher.resizable(False, False)
    headers = ["Titel", "ISBN", "Verlag", "Veröffentlichungs Datum", "Genre", "Subgenre", "Preis"]
    
    # Bereitet die Daten für die Tabelle vor
    daten = []
    for buch in bucher:
        genre_name = buch.subgenre.genre.name
        daten.append([buch.name, buch.isbn, buch.verlag, buch.veroffentlichungsdatum, genre_name, buch.subgenre.name, buch.preis])
    
    # Erstellt einen Rahmen und einen Treeview zur Anzeige der Daten in Tabellenform
    frame = CTkFrame(window_bucher)
    frame.pack(fill="both", expand=True, pady=(10, 230))
    tree = ttk.Treeview(frame, columns=headers, show="headings")
    
    # Konfiguriert die Tabellenüberschriften
    for header in headers:
        tree.heading(header, text=header, anchor=tk.CENTER)
        tree.column(header, anchor=tk.CENTER)
    
    # Fügt die Daten in die Tabelle ein
    for row in daten:
        tree.insert("", tk.END, values=row)
    tree.pack(fill="both", expand=True, padx=10, pady=10)
    
    #letzte_order = None # Variable zur Speicherung der letzten Auswahl für die Sortierreihenfolge
    #letzte_sort = None # Variable zur Speicherung der letzten Auswahl für die Sortierung nach Preis
    
    # Funktion zum Sortieren der Bücher nach Preis
    def preis_sortieren(daten, order):
        #nonlocal letzte_sort
        #letzte_sort = ("preis", order)
        if order == "Wähle eine Option":
            return daten
        elif order == "Aufsteigend":
            return sorted(daten, key=lambda x: x[6])
        elif order == "Absteigend":
            return sorted(daten, key=lambda x: x[6], reverse=True)
        return daten
    
    # Funktion zum Filtern der Bücher nach Subgenre
    def nach_subgenre_filtern(daten, selected_subgenre):
        if selected_subgenre == "Wähle eine Option":
            return daten
        return [buch for buch in daten if buch[5] == selected_subgenre] if selected_subgenre else daten

    # Funktion zum Filtern der Bücher nach Genre
    def genre_filtern(daten, selected_genre):
        if selected_genre == "Wähle eine Option":
            return daten
        return [buch for buch in daten if buch[4] == selected_genre] if selected_genre else daten
    
    # Funktion zum Sortieren der Bücher nach Name
    def name_filtern(daten, order):
        #nonlocal letzte_order
        #letzte_order = ("name", order)
        if order == "Wähle eine Option":
            return daten
        elif order == "Aufsteigend":
            return sorted(daten, key=lambda x: x[0])
        elif order == "Absteigend":
            return sorted(daten, key=lambda x: x[0], reverse=True)
        return daten
    
    # Funktion zum Erzeugen von Jahresintervallen
    def intervalle_erzeugen(startjahr, letzte_jahr, intervall=5):
        intervalle  = []
        for jahr in range(startjahr, letzte_jahr + 1, intervall):
            if jahr + intervall - 1 <= letzte_jahr:
                intervalle.append(f"{jahr}-{jahr + intervall -1}")
            else:
                intervalle.append(f"{jahr}-{letzte_jahr}")
        return intervalle
    
    # Funktion zum Filtern der Bücher nach Jahr
    def jahr_filtern(daten, intervall):
        if intervall == "Wähle eine Option":
            return daten
        startjahr, letzte_jahr = map(int, intervall.split("-"))
        return [buch for buch in daten if startjahr <= buch[3].year <= letzte_jahr]
    
    # Hauptfunktion zum Anwenden der ausgewählten Filter
    def anwenden_filters():
        gefilterte_daten = daten[:] # Kopie der Originaldaten für die Filteranwendung
        
        selected_subgenre = subgenre_combobox.get() # Ausgewähltes Subgenre aus der ComboBox holen
        if selected_subgenre and selected_subgenre != "Wähle eine Option":
            gefilterte_daten = nach_subgenre_filtern(gefilterte_daten, selected_subgenre) # Filtern nach Subgenre
        
        selected_genre = genre_combobox.get()
        if selected_genre and selected_genre != "Wähle eine Option":
            gefilterte_daten = genre_filtern(gefilterte_daten, selected_genre)
        
        sort_order = sort_combobox.get()
        if sort_order and sort_order != "Wähle eine Option":
            gefilterte_daten = preis_sortieren(gefilterte_daten, sort_order)
        
        selected_order = order_combobox.get()
        if selected_order and selected_order != "Wähle eine Option":
            gefilterte_daten = name_filtern(gefilterte_daten, selected_order)
            
        selected_intervall = jahr_combobox.get()
        if selected_intervall and selected_intervall != "Wähle eine Option":
            gefilterte_daten = jahr_filtern(gefilterte_daten, selected_intervall)
        
        aktualisiere_tabelle(gefilterte_daten) # Aktualisiert die Tabelle mit den gefilterten Daten
    
    # Funktion zum Aktualisieren der Tabelle mit neuen Daten
    def aktualisiere_tabelle(neue_daten):
        for row in tree.get_children():
            tree.delete(row)
        for row in neue_daten:
            tree.insert("", tk.END, values=row)

    # Funktion zum Zurücksetzen der Filter und Anzeige aller ursprünglichen Daten
    def restore_filtern():
        for item in tree.get_children():
            tree.delete(item)
        for autor in daten:
            tree.insert("", tk.END, values=autor)
        subgenre_combobox.set("Wähle eine Option")
        genre_combobox.set("Wähle eine Option")
        sort_combobox.set("Wähle eine Option")
        order_combobox.set("Wähle eine Option")
        jahr_combobox.set("Wähle eine Option")
    
    # Erzeugt Jahresintervalle und konfiguriert das ComboBox-Widget zur Auswahl eines Intervalls
    jahr_intervalle = intervalle_erzeugen(1994, 2020)
    jahr_default = StringVar(value="Wähle eine Option")
    jahr_combobox = CTkComboBox(window_bucher, values=jahr_intervalle, width=150, height=25, fg_color="white", border_color="blue", text_color="black", dropdown_fg_color="white", dropdown_text_color="black", button_color="blue", variable=jahr_default)
    jahr_combobox.set("Wähle eine Option")
    jahr_combobox.place(x=635, y=550)
    jahr_label = CTkLabel(window_bucher, text="Jahresbereich\nfiltern", text_color="Blue", font=("arial", 25), width=150)
    jahr_label.place(x=635, y=485)
    
    # Konfiguriert ComboBox und Label für das Filtern und Sortieren nach Namen
    order_default = StringVar(value="Wähle eine Option")
    order_combobox = CTkComboBox(window_bucher, values=["Aufsteigend", "Absteigend"], width=150, height=25, fg_color="white", border_color="blue", text_color="black", dropdown_fg_color="white", dropdown_text_color="black", button_color="blue", variable=order_default)
    order_combobox.set("Wähle eine Option")
    order_combobox.place(x=35, y=550)
    order_label = CTkLabel(window_bucher, text="Namen\nsortieren", text_color="Blue", font=("arial", 25), width=150)
    order_label.place(x=35, y=485)
    
    # Konfiguriert ComboBox und Label für das Filtern nach Subgenre
    subgenres = list(set([buch[5] for buch in daten]))
    subgenres.sort()
    subgenre_default = StringVar(value="Wähle eine Option")
    subgenre_combobox = CTkComboBox(window_bucher, values=subgenres, width=150, height=25, fg_color="white", border_color="blue", text_color="black", dropdown_fg_color="white", dropdown_text_color="black", button_color="blue", variable=subgenre_default)
    subgenre_combobox.set("Wähle eine Option")
    subgenre_combobox.place(x=1040, y=550)   
    subgenre_label = CTkLabel(window_bucher, text="Subgenre\nfiltern", text_color="Blue", font=("arial", 25), width=150)
    subgenre_label.place(x=1040, y=485)
    
    # Konfiguriert ComboBox und Label für das Filtern nach Genre
    genres = list(set([buch[4] for buch in daten]))
    genres.sort()
    genre_default = StringVar(value="Wähle eine Option")
    genre_combobox = CTkComboBox(window_bucher, values=genres, width=150, height=25, fg_color="white", border_color="blue", text_color="black", dropdown_fg_color="white", dropdown_text_color="black", button_color="blue", variable=genre_default)
    genre_combobox.set("Wähle eine Option")
    genre_combobox.place(x=835, y=550)
    genre_label = CTkLabel(window_bucher, text="Genre\nfiltern", text_color="Blue", font=("arial", 25), width=150)
    genre_label.place(x=830, y=485)
    
    # Konfiguriert ComboBox und Label für das Filtern nach Preis
    sort_default = StringVar(value="Wähle eine Option")
    sort_combobox = CTkComboBox(window_bucher, values=["Aufsteigend", "Absteigend"], width=150, height=25, fg_color="white", border_color="blue", text_color="black", dropdown_fg_color="white", dropdown_text_color="black", button_color="blue", variable=sort_default)
    sort_combobox.set("Wähle eine Option")
    sort_combobox.place(x=1230, y=550)
    sort_label = CTkLabel(window_bucher, text="Preis\nsortieren", text_color="Blue", font=("arial", 25), width=150)
    sort_label.place(x=1230, y=485)

    # Button zur Anwendung der Filter erstellen
    filtern_button = CTkButton(window_bucher, text="Anwenden", command=anwenden_filters, width=180, height=60, font=("Arial", 30))
    filtern_button.place(x=620, y=590)
    
    # Button zur Wiederherstellung der ursprünglichen Daten erstellen
    restore = CTkButton(window_bucher, text="Wiederherstellen" , command=restore_filtern)
    restore.place(x=640, y=660)
    
    # Hauptschleife für das Fenster starten
    window_bucher.mainloop()

# Funktion zur Anzeige der Daten der Klassen Genre und Subgenre    
def genre_und_subgenre_anzeigen():
    # Verbindung zur Datenbank herstellen und alle Autoren abfragen
    db = SessionLocal()
    gen_subgen = db.query(Subgenre).options(joinedload(Subgenre.genre)).all() # Abfrage aller Subgenres mit ihren Genres aus der Datenbank
    db.close()
    
    window_gen_subgen = CTk()
    window_gen_subgen.title = "Informationen zu Genres und Subgenres"
    window_gen_subgen.geometry("500x150")
    window_gen_subgen.resizable(False, False)
    headers = ["Genre", "Subgenre"]
    
    genre_dict = {}
    # Aufbau eines Dictionaries zur Organisation der Subgenres nach Genres
    for subgenre in gen_subgen:
        genre_name = subgenre.genre.name
        subgenre_name = subgenre.name
    
        if genre_name not in genre_dict:
            genre_dict[genre_name] = []
        
        genre_dict[genre_name].append(subgenre_name)
    
    frame = CTkFrame(window_gen_subgen)
    frame.pack(fill="both", expand=True)
    tree = ttk.Treeview(frame, columns=headers, show="headings")
    
    # Spaltenüberschriften für die Treeview-Tabelle setzen
    for header in headers:
        tree.heading(header, text=header, anchor=tk.CENTER)
        tree.column(header, anchor=tk.CENTER)
    
    # Einträge in die Treeview-Tabelle einfügen
    for genre_name, subgenre_list in genre_dict.items():
        tree.insert("", tk.END, values=[genre_name, ", ".join(subgenre_list)])
    tree.pack(fill="both", expand=True, padx=10, pady=10)
    
    window_gen_subgen.mainloop()
