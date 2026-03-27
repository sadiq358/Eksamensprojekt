# AI instructions

## Projektbeskrivelse
Projektet er en Python applikation, der fungerer som en digital kontaktliste. Programmet skal give brugeren mulighed for at oprette, redigere, søge og slette kontakter. Data skal gemmes i en lokal SQLite database, så kontakterne kan hentes igen næste gang programmet startes.

## Teknologier der skal bruges
- Python 3
- SQLite
- Objektorienteret programmering

## Kode
ChatGPT skal generere kode der:

- Skrives i Python
- Bruger funktioner og klasser
- Indeholder kommentarer der forklarer logikken bag koden
- Ikke alt for kompliceret kode

## Programstruktur
Projektet skal opdeles i følgende dele:


### 1. Model (Contact klasse)
Der skal oprettes en klasse som repræsenterer en kontakt.

Eksempel felter:
- name
- phone
- email

Klassen skal indeholde en constructor og metoder til at vise kontaktinformation.


### 2. Database
Der skal bruges SQLite til at gemme kontakter.

Databasefunktioner skal inkludere:

- create_database()
- add_contact()
- get_contacts()
- search_contact()
- delete_contact()


### 3. Input validering
Programmet skal validere brugerens input:
Navn:
- må kun indeholde bogstaver

Telefonnummer:
- må kun indeholde tal
- længde på 8 cifre

Email:
- skal indeholde "@"
- skal indeholde "."

Hvis input ikke er gyldigt skal brugeren få en fejlbesked.


### 4. Grafisk brugergrænseflade (GUI)
Programmet skal indeholde en grafisk brugergrænseflade, som åbner i et vindue når programmet startes. Brugerfladen skal gøre det muligt for brugeren at interagere med programmet ved hjælp af knapper og inputfelter.

Brugeren skal kunne bruge følgende funktioner via knapper i vinduet:

1. Tilføj kontakt  
2. Vis alle kontakter  
3. Søg kontakt  
4. Slet kontakt