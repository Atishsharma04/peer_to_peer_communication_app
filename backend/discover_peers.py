from zeroconf import Zeroconf, ServiceBrowser

SERVICE_TYPE = "_p2pchat._tcp.local."

peers = []

class Listener:

    def add_service(self, zeroconf, service_type, name):

        info = zeroconf.get_service_info(service_type, name)

        if info:

            ip = ".".join(map(str, info.addresses[0]))
            port = info.port

            peer = {
                "ip": ip,
                "port": port
            }

            if peer not in peers:
                peers.append(peer)

            print("Peer discovered:", peer)

    # Required by new Zeroconf versions
    def update_service(self, zeroconf, service_type, name):
        pass


zeroconf = Zeroconf()

listener = Listener()

browser = ServiceBrowser(
    zeroconf,
    SERVICE_TYPE,
    listener
)

print("Searching for peers...")