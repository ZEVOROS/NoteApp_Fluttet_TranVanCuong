import 'package:flutter/material.dart';

import '../../models/note.dart';
import '../../services/note_service.dart';
import 'note_edit_screen.dart';

class NoteDetailScreen extends StatelessWidget {
  final Note note;
  final NoteService noteService = NoteService();

  NoteDetailScreen({super.key, required this.note});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(note.title.isEmpty
            ? 'Chi tiết ghi chú'
            : note.title),
        actions: [
          IconButton(
            icon: const Icon(Icons.edit),
            onPressed: () {
              Navigator.push(
                context,
                MaterialPageRoute(
                  builder: (_) => NoteEditScreen(note: note),
                ),
              );
            },
          ),
          IconButton(
            icon: const Icon(Icons.delete),
            onPressed: () async {
              await noteService.deleteNote(note.id);
              if (!context.mounted) return;
              Navigator.pop(context);
            },
          ),
        ],
      ),
      body: Container(
        width: double.infinity,
        padding: const EdgeInsets.all(16),
        color: Color(note.color),
        child: Text(
          note.content,
          style: const TextStyle(fontSize: 16),
        ),
      ),
    );
  }
}
