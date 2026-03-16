from zeroconf import Zeroconf, ServiceInfo
import socket

SERVICE_TYPE = "_p2pchat._tcp.local."
PORT = 8000

zeroconf = Zeroconf()

hostname = socket.gethostname()

# Get LAN IP
ip = socket.gethostbyname(hostname)

service_name = f"{hostname}._p2pchat._tcp.local."

info = ServiceInfo(
    SERVICE_TYPE,
    service_name,
    addresses=[socket.inet_aton(ip)],
    port=PORT,
    properties={},
)

print("Broadcasting peer on network")
print("Peer name:", hostname)
print("IP address:", ip)
print("Port:", PORT)

zeroconf.register_service(info)

try:
    input("\nPeer advertisement active. Press Enter to stop...\n")
finally:
    print("Stopping peer advertisement...")
    zeroconf.unregister_service(info)
    zeroconf.close()