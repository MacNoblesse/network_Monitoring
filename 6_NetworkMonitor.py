import psutil, subprocess, logging, schedule, time
from datetime import datetime

logging.basicConfig(
    filename= "networkMonitor.log",
    level= logging.INFO,
    format= "%(asctime)s - %(levelname)s - %(message)s"
)

class NetworkMonitor:
    def afficherStatsReseau(self):
        #Statistiques globales
        net = psutil.net_io_counters()
        print("=== Statistiques globales ===\n")
        print(f"\t\tDonnees(octets)\nEnvoyes : {net.bytes_sent / 1024:.2f} Ko\t Recus : {net.bytes_recv / 1024:.2f} Ko")
        print(f"\t\tPaquets\nEnvoyes : {net.packets_sent}\t Recus : {net.packets_recv}")
        print(f"\t\tPaquets corrompus\n Entrants : {net.errin}\t Sortants : {net.errout}")
        print(f"\t\tPaquets perdus\n Entrants : {net.dropin}\t Sortants : {net.dropout}\n\n")
        logging.info(f"\t\tDonnees(octets)\nEnvoyes : {net.bytes_sent / 1024:.2f} Ko\t Recus : {net.bytes_recv / 1024:.2f} Ko")
        logging.info(f"\t\t\t\tPaquets\nEnvoyes : {net.packets_sent}\t Recus : {net.packets_recv}")
        logging.info(f"\t\tPaquets corrompus\n Entrants : {net.errin}\t Sortants : {net.errout}")
        logging.info(f"\t\tPaquets perdus\n Entrants : {net.dropin}\t Sortants : {net.dropout}\n\n")

        #Statistiques par interface
        interfaces = psutil.net_io_counters(pernic=True)
        print("\n=== Statistiques par interface ===")
        for iface, stats in interfaces.items():
            print(f"{iface} -> Envoyes : {stats.bytes_sent / 1024:.2f} Ko | Recus : {stats.bytes_recv / 1024:.2f} Ko")
            logging.info(f"{iface} -> Envoyes : {stats.bytes_sent / 1024:.2f} Ko | Recus : {stats.bytes_recv / 1024:.2f} Ko")

    #Verifier la connectivite a internet
    def check_internet(self):
        try:
            subprocess.check_call(["ping", "-c", "1", "8.8.8.8"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("La connexion internet passe bien")
            logging.info("La connexion internet passe bien")
            return True
        except subprocess.CalledProcessError:
            print("Pas de connexion internet")
            logging.info("Pas de connexion internet")
            return False
        
    #Lister les 5 premieres connexions reseau actives
    def listConnexionsActives(self):
        conns = psutil.net_connections(kind="inet")
        for c in conns[:5]:
            print(c.laddr, "->", c.raddr, c.status, c.pid)
            logging.info(f"Addresse Locale : {c.laddr} ->,\t Adresse distante : {c.raddr},\t Status : {c.status},\t PID : {c.pid}")


def sauvegarde_auto():
    netAdmin = NetworkMonitor()
    logging.info("=== Statistiques globales et par interface du reseau")
    netAdmin.afficherStatsReseau()

    logging.info("\n=== Verification de la connectivite a internet ===")
    netAdmin.check_internet()

    logging.info("Premieres connexions reseaux actives")
    netAdmin.listConnexionsActives()
    

#Principal
if __name__ == "__main__":
    schedule.every(10).minutes.do(sauvegarde_auto)
    print("⏳ Surveillance réseau planifiée toutes les 10 minutes...")

    while True:
        schedule.run_pending()
        time.sleep(1)

