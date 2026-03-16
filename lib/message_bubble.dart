import 'package:flutter/material.dart';

class MessageBubble extends StatelessWidget {

  final String message;
  final bool isMe;

  MessageBubble({required this.message, required this.isMe});

  @override
  Widget build(BuildContext context) {

    return Container(

      alignment: isMe ? Alignment.centerRight : Alignment.centerLeft,

      padding: EdgeInsets.all(10),

      child: Container(
        padding: EdgeInsets.all(12),

        decoration: BoxDecoration(
          color: isMe ? Colors.blue : Colors.grey,
          borderRadius: BorderRadius.circular(10),
        ),

        child: Text(
          message,
          style: TextStyle(color: Colors.white),
        ),
      ),
    );
  }
}