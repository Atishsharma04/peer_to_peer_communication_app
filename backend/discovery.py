from zeroconf import Zeroconf, ServiceInfo
import socket


SERVICE_TYPE = "_p2pchat._tcp.local."
PORT = 5000


zeroconf = Zeroconf()


# Get correct LAN IP
hostname = socket.gethostname()
ip = socket.gethostbyname(hostname)


# Unique service name
service_name = f"{hostname}._p2pchat._tcp.local."


info = ServiceInfo(
    SERVICE_TYPE,
    service_name,
    addresses=[socket.inet_aton(ip)],
    port=PORT,
    properties={},
)


print("Registering peer on network")
print("Peer name:", hostname)
print("IP address:", ip)
print("Port:", PORT)


zeroconf.register_service(info)


try:
    input("\nPeer discovery active. Press Enter to stop...\n")

finally:
    print("Stopping peer discovery...")

    zeroconf.unregister_service(info)

    zeroconf.close()






