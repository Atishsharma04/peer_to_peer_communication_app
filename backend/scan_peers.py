from zeroconf import Zeroconf, ServiceBrowser


class PeerListener:

    def add_service(self, zeroconf, service_type, name):

        info = zeroconf.get_service_info(service_type, name)

        if info:

            ip = ".".join(map(str, info.addresses[0]))

            print("\nPeer detected")
            print("Name :", name)
            print("IP   :", ip)
            print("Port :", info.port)
            print("--------------------------")


zeroconf = Zeroconf()

listener = PeerListener()

browser = ServiceBrowser(
    zeroconf,
    "_p2pchat._tcp.local.",
    listener
)

print("Scanning for peers on LAN...\n")

try:
    input("Press ENTER to stop scanning...\n")

finally:
    print("Stopping peer scanner...")
    zeroconf.close()