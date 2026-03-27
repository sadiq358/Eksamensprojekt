# Her har jeg lavet mit klasse som bruger objektorienteret programmering

class Contact:
    # Her har jeg lavet en constructor som bliver kørt hver gang et nyt objekt bliver oprettet.
    def __init__(self, name, phone, email):
        # Her får jeg gemt værdierne i selve objektet, så hver kontakt har sin egen data.
        self.name = name
        self.phone = phone
        self.email = email
    # Den gør at objektet bliver vist med et pænere tekst.
    def __str__(self):
        # Funktionen returnerer en tekst med kontaktens oplysninger
        return f"{self.name} - {self.phone} - {self.email}"