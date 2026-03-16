import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/peer.dart';

class ApiService {

  // FastAPI server address
  // static const String baseUrl = "http://127.0.0.1:8000";
  static const String baseUrl = "http://10.155.250.40:8000";

  // Get peer list (for future peer discovery)
  static Future<List<Peer>> fetchPeers() async {

    final response = await http.get(Uri.parse("$baseUrl/peers"));

    if (response.statusCode == 200) {

      List data = jsonDecode(response.body);

      return data.map((peer) => Peer.fromJson(peer)).toList();

    } else {
      throw Exception("Failed to load peers");
    }
  }

  // Send message to backend
  static Future<void> sendMessage(String text) async {

    await http.post(
      Uri.parse("$baseUrl/send"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({"text": text}),
    );
  }

  // Get messages from backend
  static Future<List<String>> getMessages() async {

    final response = await http.get(Uri.parse("$baseUrl/messages"));

    if (response.statusCode == 200) {

      final data = jsonDecode(response.body);

      return List<String>.from(data["messages"]);

    } else {
      throw Exception("Failed to load messages");
    }
  }
}