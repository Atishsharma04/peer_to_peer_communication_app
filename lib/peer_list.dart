import 'package:flutter/material.dart';
import 'models/peer.dart';
import 'services/api_service.dart';
import 'chat_screen.dart';

class PeerList extends StatefulWidget {
  @override
  _PeerListState createState() => _PeerListState();
}

class _PeerListState extends State<PeerList> {

  late Future<List<Peer>> peers;

  @override
  void initState() {
    super.initState();
    peers = ApiService.fetchPeers();
  }

  @override
  Widget build(BuildContext context) {

    return Scaffold(
      appBar: AppBar(title: Text("Available Peers")),

      body: FutureBuilder<List<Peer>>(
        future: peers,

        builder: (context, snapshot) {

          if (!snapshot.hasData) {
            return Center(child: CircularProgressIndicator());
          }

          final peerList = snapshot.data!;

          return ListView.builder(
            itemCount: peerList.length,

            itemBuilder: (context, index) {

              final peer = peerList[index];

              return ListTile(
                title: Text(peer.ip),

                onTap: () {

                  Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (_) => ChatScreen(peer: peer),
                    ),
                  );
                },
              );
            },
          );
        },
      ),
    );
  }
}