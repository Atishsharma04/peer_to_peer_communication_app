class Peer {
  final String ip;
  final int port;

  Peer({required this.ip, required this.port});

  factory Peer.fromJson(Map<String, dynamic> json) {
    return Peer(
      ip: json['ip'],
      port: json['port'],
    );
  }
}