# Her importerer jeg biblioteket "tkinter" som skal bruges til at lave GUI. 
import tkinter as tk
# Her importerer jeg contact klassen, som skal bruges til at oprette kontakt objekter.
from contact import Contact
# Her importerer jeg alle funktioner fra db_manager, som bruges til at arbejde med databasen. 
from db_manager import *

# Farverne til applikationen
BG = "#B1B1B2"
CARD = "#ffffff"
TEXT = "#111827"
ACCENT = "#36BE3A"
DANGER = "#dc2626"

# Her bliver navn valideret, det vil sige funktionen tjekker om navnet er gyldigt.
def validate_name(name):
    name = name.strip()
    return name != "" and any(c.isalpha() for c in name)

# I de to funktioner sker der det samme, bare med telefonnummer og email i stedet. Funktionen tjekker om kravene er opfyldt.
def validate_phone(phone):
    return phone.isdigit() and len(phone) == 8

def validate_email(email):
    return "@" in email and "." in email

# Denne funktionen viser en besked om status i mit program. Beskeden forsvinder af sig selv efter 2 sekunder
def set_status(text, color):
    status_label.config(text=text, fg=color)
    root.after(2000, lambda: status_label.config(text=""))

# Funktionen kører kun når brugeren trykker på den grønne knap som er "Tilføj". Den henter oplysningerne fra inputfelterne. 
def add_contact():
    name = entry_name.get()
    phone = entry_phone.get()
    email = entry_email.get()

# Det er de tre funktioner hvor oplysningerne valideres
    if not validate_name(name):
        set_status("Navn fejl!", DANGER)
        return

    if not validate_phone(phone):
        set_status("Telefon skal være 8 cifre!", DANGER)
        return

    if not validate_email(email):
        set_status("Email fejl!", DANGER)
        return
    
    # Her opretter denne funktion et kontakt objekt.
    insert_contact(Contact(name, phone, email))

    # Her vises en besked til brugeren når en kontakt bliver tilføjet 
    set_status("Kontakt tilføjet!", ACCENT)

    # Her bliver felterne gjort rent.
    clear_inputs()

# Denne funktion sørger for at der bliver slettet en kontakt fra databasen. 
def delete_contact_gui(cid):
    delete_contact(cid)
    # Her bliver listen opdateret efter fjernelse af en kontakt. Der vises en besked om at kontakten er slettet.
    show_contacts()
    set_status("Kontakt slettet!", DANGER)

# I den funktion sørger man for at der kan redigeres i kontaktoplysningerne som allerede eksisterer. Funktionen åbner en anden lille vindue, hvor man kan ændre det og gemme igen.
def edit_contact_popup(contact):
    win = tk.Toplevel(root)
    win.title("Rediger")
    win.configure(bg=BG)

# Denne funktion laver et inputfelt med label og indsætter de gamle værdier ind.
    def make_entry(label, value, row):
        tk.Label(win, text=label, bg=BG, fg=TEXT).grid(row=row, column=0, pady=5)
        e = tk.Entry(win)
        e.insert(0, value)
        e.grid(row=row, column=1, pady=5)
        return e
    
# Her bliver de inputfelter med nuværende værdier fra kontakten oprettet.
    e_name = make_entry("Navn", contact[1], 0)
    e_phone = make_entry("Telefon", contact[2], 1)
    e_email = make_entry("Email", contact[3], 2)

# Det er den funktion som bliver kørt når brugeren trykker på "Gem"
    def save():
        # Her henter funktionen de nye værdier som er skrevet i felterne. 
        n, p, e = e_name.get(), e_phone.get(), e_email.get()

        # Her tjekker den om de nye værdier opfylder kravene.
        if not validate_name(n):
            set_status("Navn fejl!", DANGER)
            return
        if not validate_phone(p):
            set_status("Telefon fejl!", DANGER)
            return
        if not validate_email(e):
            set_status("Email fejl!", DANGER)
            return

        # Kontakten bliver opdateret i databasen.
        update_contact(contact[0], n, p, e)

        # Denne funktion sørger for at lukke den lille vindue, da man har trykket gem efter have redigeret.
        win.destroy()

        # Listen bliver opdateret ind i applikationen så man kan se ændringerne.
        show_contacts()

        # Viser statusbesked, den er nævnt tidligere
        set_status("Kontakt opdateret!", ACCENT)

    # Her opretter man knappen til at gemme ændringerne.
    tk.Button(win, text="Gem", bg=ACCENT, fg="white", command=save).grid(row=3, columnspan=2, pady=10)

# Her definerer jeg en funktion som skal vise kontakerne når den kører.
def show_contacts(data=None):
    # Den sørger for at fjerne teksten i midten.
    placeholder_frame.pack_forget()
    # Her vises området hvor kontakterne skal stå
    contacts_frame.pack(fill="both", expand=True)

    # Her bliver der sørget for at gamle kontakter bliver fjernet, så listen ikke bliver dobbelt.
    for w in contacts_frame.winfo_children():
        w.destroy()
    # I denne linje bruges data fra søgning, hvis det er sendt. Hvis der ikke er sendt noget, hentes alle kontakter fra databasen.
    contacts = data if data else get_all_contacts()

    # Linjen gør at, hvis der ikke findes nogen kontakter så bliver der vist en besked
    if not contacts:
        tk.Label(
            contacts_frame,
            text="Ingen kontakter fundet!",
            bg=BG,
            fg="#6b7280",
            font=("Arial", 14)
        ).pack(pady=50)
        return
    # Her bliver alle kontakter gennemgået
    for c in contacts:
        # I den her funktion bliver der oprettet en boks for hver kontakt der eksisterer.
        card = tk.Frame(contacts_frame, bg=CARD, bd=1, relief="solid")
        card.pack(fill="x", padx=15, pady=6)

        # Her oprettes et område til kontaktens info
        info = tk.Frame(card, bg=CARD)
        info.pack(side="left", padx=10, pady=8)

        # Navn og ID bliver vist med større og fed skrift
        tk.Label(info, text= f"ID: {c[0]} - {c[1]}", bg=CARD, fg=TEXT, font=("Arial", 11, "bold")).pack(anchor="w")

        # Telefon og email bliver vist under navnet
        tk.Label(info, text=f"{c[2]} • {c[3]}", bg=CARD, fg="#6b7280").pack(anchor="w")

        # Den opretter et område til rediger og slet knapperne.
        btns = tk.Frame(card, bg=CARD)
        btns.pack(side="right", padx=10)

        # Rediger knappen oprettes
        tk.Button(btns, text="✏️", bg=CARD, bd=0, command=lambda x=c: edit_contact_popup(x)).pack(side="right", padx=5)

        # Slet knappen oprettes
        tk.Button(btns, text="🗑️", bg=CARD, fg=DANGER, bd=0, command=lambda x=c[0]: delete_contact_gui(x)).pack(side="right")

# Funktionen bruges for at kunne søge efter kontakter
def search_contacts_gui():
    # Den henter teksten fra søgefeltet
    keyword = entry_search.get().lower()
    results = []

    # Alle kontakter gennemgås igen
    for c in get_all_contacts():
        # Den her funktion gør søgningen dygtig. Her tjekker den efter om søgeordet findes i navn, telefon eller email. 
        if keyword in c[1].lower() or keyword in c[2] or keyword in c[3].lower():
            results.append(c)
    # Her viser den de kontakter som matcher søgningen.
    show_contacts(results)

# Funktionen rydder inputfelterne
def clear_inputs():
    entry_name.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    entry_email.delete(0, tk.END)


# GUI
# Her oprettes hovedvinduet
root = tk.Tk()

# Der bliver givet en titel til programmet
root.title("Kontaktliste")

# Størrelsen af vinduet der åbnes
root.geometry("650x600")

# Baggrund
root.configure(bg=BG)

# Der oprettes en tabel i databasen hvis den ikke findes for at gemme kontakterne.
create_table()

# Her oprettes en boks til inputfelterne.
frame_input = tk.Frame(root, bg=CARD)
frame_input.pack(padx=15, pady=10, fill="x")

# Funktionen sørger for at lave et inputfelt med label.
def make_input(label, row):
    tk.Label(frame_input, text=label, bg=CARD, fg=TEXT).grid(row=row, column=0, padx=5, pady=5)
    e = tk.Entry(frame_input)
    e.grid(row=row, column=1, padx=5, pady=5)
    return e

# Inputfelter bliver oprettet
entry_name = make_input("Navn", 0)
entry_phone = make_input("Telefon", 1)
entry_email = make_input("Email", 2)

# Denne linje sørger for at oprette en knap til at tilføje en kontakt
tk.Button(frame_input, text="Tilføj", bg=ACCENT, fg="white", command=add_contact).grid(row=3, columnspan=2, pady=10)

# Søgefelt oprettes
frame_search = tk.Frame(root, bg=CARD)
frame_search.pack(padx=15, pady=10, fill="x")

# Funktionen laver et inpultfelt til brugeren så man kan skrive.
entry_search = tk.Entry(frame_search)

# Den sørger for inputfeltet befinder sig i venstre side af boksen med afstand rundt om
entry_search.pack(side="left", padx=10, pady=5, fill="x", expand=True)

# Der bliver lavet et knap til "søgning" og "vis alle".
tk.Button(frame_search, text="Søg", command=search_contacts_gui).pack(side="left", padx=5)
tk.Button(frame_search, text="Vis alle", command=show_contacts).pack(side="left", padx=5)

# Den opretter boksen som man ser i starten før man trykker "vis alle".
placeholder_frame = tk.Frame(root, bg=BG)
placeholder_frame.pack(expand=True)

# Funktionen viser teksten i midten
tk.Label(
    placeholder_frame,
    text="Tryk på 'Vis alle' for at se kontakter",
    bg=BG,
    fg="#6b7280",
    font=("Arial", 14)
).pack()

# Den opretter området hvor kontakterne skal vises til brugeren
contacts_frame = tk.Frame(root, bg=BG)

# Den opretter statusfeltet helt nederst.
status_label = tk.Label(root, text="", bg=BG, fg=ACCENT, font=("Arial", 14, "bold"))
status_label.pack(pady=10)

# Programmet starter og GUI bliver holdt kørende via loopfunktionen
root.mainloop()