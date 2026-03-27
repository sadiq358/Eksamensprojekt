# Jeg importerer SQLite 3
import sqlite3

# Denne fil bruger jeg for at håndtere min database

# Funktionen opretter forbindelse til databasen "contacts.db"
def create_connection():
    return sqlite3.connect("contacts.db")

# Den opretter en tabel i databasen
def create_table():
    # Den opretter forbindelse hvis den ikke er forbundet endnu
    conn = create_connection()

    # Der bruges cursor for at kunne køre SQL kommandoerne.
    cursor = conn.cursor()

    # Her opretter den tabellen hvis den ikke findes i forvejen
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        email TEXT
    )
    """)
    # den gemmer ændringerne i databasen
    conn.commit()

    # Forbindelsen bliver lukket ned
    conn.close()

# Funktionen indsætter en ny kontakt i databasen. Den modtager et contact objekt med name, phone pg email.
def insert_contact(contact):
    conn = create_connection()
    cursor = conn.cursor()

# Data indsættes ved hjælp af SQL
    cursor.execute("""
    INSERT INTO contacts (name, phone, email)
    VALUES (?, ?, ?)
    """, (contact.name, contact.phone, contact.email))

    conn.commit()
    conn.close()

# Funktionen henter alle kontaktoplysninger fra databasen og returnerer en liste med alle kontakter.
def get_all_contacts():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM contacts")
    # Gemmer alle resultaterne
    rows = cursor.fetchall() 

    conn.close()
    return rows

# Funktionen søger efter kontakter baseret på søgerinput.
def search_contact(name):
    conn = create_connection()
    cursor = conn.cursor()

# Funktionen anvender "LIKE" til at finde delvise matches. Hvis man fx skriver "ra" så finder den "Rasmus".
    cursor.execute("""
    SELECT * FROM contacts 
    WHERE name LIKE ?
    """, ('%' + name + '%',))

    results = cursor.fetchall()

    conn.close()
    return results

# Den her funktion sletter en kontakt fra databasen
def delete_contact(contact_id):
    conn = create_connection()
    cursor = conn.cursor()

    # Hvert kontakt har en id i databasen. En kontakt bliver slettet fra databasen baseret på id nummeret. 
    cursor.execute("""
    DELETE FROM contacts WHERE id = ?
    """, (contact_id,))

    conn.commit()
    conn.close()

# Funktionen opdaterer en eksisterende kontakt i databasen.
def update_contact(contact_id, name, phone, email):
    conn = create_connection()
    cursor = conn.cursor()
    # Der kan ændres på navn, telefon og email i en kontakt baseret på id.
    cursor.execute("""
    UPDATE contacts
    SET name = ?, phone = ?, email = ?
    WHERE id = ?
    """, (name, phone, email, contact_id))

    conn.commit()
    conn.close()