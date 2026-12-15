import logging

logging.basicConfig(
    filename="reservations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class ReservationException(Exception):
    def __init__(self, message):
        super().__init__(message)


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


class Evenement:
    def __init__(self, nom, capacite):
        if capacite <= 0:
            raise NombreInvalideException("Capacité invalide.")

        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0

    def reserver(self, nom_client, nb_places):
        try:
            if not nom_client or not nom_client.strip():
                raise NomClientInvalideException("Nom du client requis.")

            if nb_places <= 0:
                raise NombreInvalideException("Nombre de places invalide.")

            if self.places_reservees + nb_places > self.capacite:
                raise CapaciteDepasseeException("Capacité dépassée.")

            self.places_reservees += nb_places

            message = f"Réservation confirmée pour {nom_client} ({nb_places} places)."
            logging.info(message)
            print(message)

        except ReservationException as e:
            logging.error(f"Échec de réservation : {e}")
            raise

    def afficher(self):
        print(
            f"Événement: {self.nom} — "
            f"{self.places_reservees}/{self.capacite} places réservées"
        )


if __name__ == "__main__":
    event = Evenement("Concert", 5)

    try:
        event.reserver("Alice", 2)
        event.reserver("Bob", 3)
        event.reserver("Charlie", 1)

    except ReservationException as e:
        print("Erreur:", e)

    finally:
        event.afficher()