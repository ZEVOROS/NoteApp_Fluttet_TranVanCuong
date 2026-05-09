import 'package:flutter/material.dart';

import '../../models/note.dart';
import '../../services/auth_service.dart';
import '../../services/note_service.dart';

import 'note_edit_screen.dart';
import 'note_detail_screen.dart';
import '../settings/settings_screen.dart';

import '../../widgets/note_card.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final NoteService noteService = NoteService();
  final TextEditingController searchCtrl = TextEditingController();

  String keyword = '';

  @override
  void dispose() {
    searchCtrl.dispose();
    super.dispose();
  }

  /// FILTER NOTE
  List<Note> filterNotes(List<Note> notes) {
    if (keyword.isEmpty) return notes;

    final lower = keyword.toLowerCase();

    return notes.where((note) {
      final inTitle = note.title.toLowerCase().contains(lower);
      final inContent = note.content.toLowerCase().contains(lower);
      final inTags = note.tagIds.any((tagId) {
        return tagId.toLowerCase().contains(lower.replaceAll('#', ''));
      });

      return inTitle || inContent || inTags;
    }).toList();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('My Notes'),
        actions: [
          /// SETTINGS
          IconButton(
            icon: const Icon(Icons.settings),
            onPressed: () {
              Navigator.push(
                context,
                MaterialPageRoute(
                  builder: (_) => const SettingsScreen(),
                ),
              );
            },
          ),

          /// LOGOUT
          IconButton(
            icon: const Icon(Icons.logout),
            onPressed: () async {
              await AuthService().logout();
            },
          ),
        ],
      ),

      body: Column(
        children: [
          /// SEARCH BAR
          Padding(
            padding: const EdgeInsets.fromLTRB(12, 8, 12, 4),
            child: TextField(
              controller: searchCtrl,
              decoration: InputDecoration(
                hintText: 'Tìm theo tiêu đề...',
                prefixIcon: const Icon(Icons.search),
                filled: true,
                fillColor: Colors.grey.shade100,
                border: OutlineInputBorder(
                  borderRadius: BorderRadius.circular(14),
                  borderSide: BorderSide.none,
                ),
              ),
              onChanged: (value) {
                setState(() {
                  keyword = value.trim();
                });
              },
            ),
          ),

          Expanded(
            child: StreamBuilder<List<Note>>(
              stream: noteService.getNotes(),
              builder: (context, snapshot) {
                if (snapshot.connectionState ==
                    ConnectionState.waiting) {
                  return const Center(
                    child: CircularProgressIndicator(),
                  );
                }

                if (!snapshot.hasData ||
                    snapshot.data!.isEmpty) {
                  return const Center(
                    child: Text(
                      'Chưa có ghi chú nào',
                      style: TextStyle(color: Colors.grey),
                    ),
                  );
                }

                final filtered =
                filterNotes(snapshot.data!);

                if (filtered.isEmpty) {
                  return const Center(
                    child: Text(
                      'Không tìm thấy ghi chú',
                      style: TextStyle(color: Colors.grey),
                    ),
                  );
                }

                return ListView.builder(
                  padding: const EdgeInsets.all(12),
                  itemCount: filtered.length,
                  itemBuilder: (context, index) {
                    final note = filtered[index];

                    return NoteCard(
                      note: note,
                      onTap: () {
                        Navigator.push(
                          context,
                          MaterialPageRoute(
                            builder: (_) =>
                                NoteDetailScreen(note: note),
                          ),
                        );
                      },
                    );
                  },
                );
              },
            ),
          ),
        ],
      ),

      /// ADD NOTE
      floatingActionButton: FloatingActionButton(
        child: const Icon(Icons.add),
        onPressed: () {
          Navigator.push(
            context,
            MaterialPageRoute(
              builder: (_) => const NoteEditScreen(),
            ),
          );
        },
      ),
    );
  }
}
