from customtkinter import CTk, CTkButton # Importiere benutzerdefinierte CTk und CTkButton Klassen
from Funktionen import autoren_anzeigen, bucher_anzeigen, genre_und_subgenre_anzeigen # Importiere Funktionen zur Anzeige von Autoren, Büchern und Genres/Subgenres

bg_color = "#BABEC1"
fg_color = "#DFE8EF"

def run():
    app = CTk() # Erstelle eine CTk Anwendung
    app.title = ("Suchsystem für Buchinformationen") # Setze den Anwendungstitel
    app.geometry("850x600") # Setze die Anwendungsgröße auf 850x600 Pixel
    app.resizable(False, False) # Deaktiviere die Größenänderbarkeit der Anwendung
    app.config(bg="azure") # Setze den Hintergrund der Anwendung auf Azure-Blau
        
    # Schaltfläche zur Anzeige der Autoren mit entsprechenden Eigenschaften und Positionierung
    autor_anzeigen = CTkButton(app, text="Autoren\nanzeigen", font=("sans rerif",35), text_color="coral", bg_color=fg_color, fg_color="light goldenrod", width=280, height=155, border_width=3, border_color="black", border_spacing=0, anchor="center", command=autoren_anzeigen)
    autor_anzeigen.place(x=110, y=30)

    # Schaltfläche zur Anzeige der Bücher mit entsprechenden Eigenschaften und Positionierung
    buch_anzeigen = CTkButton(app, text="Bucher\nanzeigen", font=("sans rerif",35), text_color="coral", bg_color=fg_color, fg_color="light goldenrod", width=280, height=155, border_width=3, border_color="black", border_spacing=0, anchor="center", command=bucher_anzeigen)
    buch_anzeigen.place(x=470, y=220)

    # Schaltfläche zur Anzeige der Genres und Subgenres mit entsprechenden Eigenschaften und Positionierung
    genre_anzeigen = CTkButton(app, text="Genres und\nsubgenres\nanzeigen", font=("sans rerif",35), text_color="coral", bg_color=fg_color, fg_color="light goldenrod", width=280, height=155, border_width=3, border_color="black", border_spacing=0, anchor="center", command=genre_und_subgenre_anzeigen)
    genre_anzeigen.place(x=110, y=410)

    app.mainloop()
