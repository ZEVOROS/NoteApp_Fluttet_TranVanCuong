import 'package:flutter/material.dart';

import '../../models/note.dart';
import '../../models/tag.dart';
import '../../services/note_service.dart';
import '../../services/tag_service.dart';

class NoteEditScreen extends StatefulWidget {
  final Note? note;

  const NoteEditScreen({super.key, this.note});

  @override
  State<NoteEditScreen> createState() => _NoteEditScreenState();
}

class _NoteEditScreenState extends State<NoteEditScreen> {
  final titleCtrl = TextEditingController();
  final contentCtrl = TextEditingController();
  final tagInputCtrl = TextEditingController();

  final noteService = NoteService();
  final tagService = TagService();

  List<String> selectedTagIds = [];

  /// NOTE COLOR (GIỮ NGUYÊN)
  int selectedColor = Colors.white.toARGB32();

  /// TAG COLOR (MỚI)
  int selectedTagColor = Colors.blue.toARGB32();

  @override
  void initState() {
    super.initState();
    if (widget.note != null) {
      titleCtrl.text = widget.note!.title;
      contentCtrl.text = widget.note!.content;
      selectedTagIds = List<String>.from(widget.note!.tagIds);
      selectedColor = widget.note!.color;
    }
  }

  @override
  void dispose() {
    titleCtrl.dispose();
    contentCtrl.dispose();
    tagInputCtrl.dispose();
    super.dispose();
  }

  Future<void> addNewTag() async {
    final name = tagInputCtrl.text.trim();
    if (name.isEmpty) return;

    final tagId = await tagService.addTag(
      name,
      selectedTagColor,
    );

    if (!mounted) return;
    setState(() {
      selectedTagIds.add(tagId);
      tagInputCtrl.clear();
    });
  }

  Future<void> saveNote() async {
    final note = Note(
      id: widget.note?.id ?? '',
      title: titleCtrl.text.trim(),
      content: contentCtrl.text.trim(),
      tagIds: selectedTagIds,
      color: selectedColor,
    );

    if (widget.note == null) {
      await noteService.addNote(note);
    } else {
      await noteService.updateNote(note);
    }

    if (!mounted) return;
    Navigator.pop(context);
  }

  /// PICK NOTE COLOR (GIỮ NGUYÊN)
  Widget _buildNoteColorPicker() {
    final colors = [
      Colors.white,
      Colors.green.shade100,
      Colors.blue.shade100,
      Colors.yellow.shade100,
      Colors.pink.shade100,
      Colors.orange.shade100,
    ];

    return Wrap(
      spacing: 10,
      children: colors.map((c) {
        final value = c.toARGB32();
        return GestureDetector(
          onTap: () {
            setState(() {
              selectedColor = value;
            });
          },
          child: CircleAvatar(
            radius: 16,
            backgroundColor: c,
            child: selectedColor == value
                ? const Icon(Icons.check, size: 18)
                : null,
          ),
        );
      }).toList(),
    );
  }

  /// PICK TAG COLOR (MỚI)
  Widget _buildTagColorPicker() {
    final colors = [
      Colors.blue,
      Colors.green,
      Colors.red,
      Colors.orange,
      Colors.purple,
      Colors.brown,
    ];

    return Wrap(
      spacing: 8,
      children: colors.map((c) {
        final value = c.toARGB32();
        return GestureDetector(
          onTap: () {
            setState(() {
              selectedTagColor = value;
            });
          },
          child: CircleAvatar(
            radius: 14,
            backgroundColor: c,
            child: selectedTagColor == value
                ? const Icon(Icons.check, size: 16, color: Colors.white)
                : null,
          ),
        );
      }).toList(),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(widget.note == null ? 'Thêm ghi chú' : 'Sửa ghi chú'),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            /// NOTE CARD
            Container(
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(
                color: Color(selectedColor),
                borderRadius: BorderRadius.circular(16),
                boxShadow: [
                  BoxShadow(
                    color: Colors.black.withValues(alpha: 0.08),
                    blurRadius: 10,
                    offset: const Offset(0, 4),
                  ),
                ],
              ),
              child: Column(
                children: [
                  TextField(
                    controller: titleCtrl,
                    style: const TextStyle(
                      fontSize: 18,
                      fontWeight: FontWeight.bold,
                    ),
                    decoration: const InputDecoration(
                      hintText: 'Tiêu đề',
                      border: InputBorder.none,
                    ),
                  ),
                  const Divider(),
                  TextField(
                    controller: contentCtrl,
                    maxLines: 6,
                    decoration: const InputDecoration(
                      hintText: 'Nội dung ghi chú...',
                      border: InputBorder.none,
                    ),
                  ),
                ],
              ),
            ),

            const SizedBox(height: 16),
            const Text('Màu ghi chú'),
            const SizedBox(height: 8),
            _buildNoteColorPicker(),

            const SizedBox(height: 24),

            /// ADD TAG
            Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: tagInputCtrl,
                    decoration: InputDecoration(
                      labelText: 'Thêm tag',
                      border: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(12),
                      ),
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                IconButton(
                  icon: const Icon(Icons.add_circle, size: 32),
                  onPressed: addNewTag,
                ),
              ],
            ),

            const SizedBox(height: 8),
            const Text('Màu tag'),
            const SizedBox(height: 6),
            _buildTagColorPicker(),

            const SizedBox(height: 16),

            /// TAG LIST
            StreamBuilder<List<Tag>>(
              stream: tagService.getTags(),
              builder: (context, snapshot) {
                if (!snapshot.hasData) return const SizedBox();

                return Wrap(
                  spacing: 8,
                  children: snapshot.data!.map((tag) {
                    final selected = selectedTagIds.contains(tag.id);
                    return FilterChip(
                      label: Text(tag.name),
                      selected: selected,
                      selectedColor: Color(tag.color),
                      onSelected: (value) {
                        setState(() {
                          value
                              ? selectedTagIds.add(tag.id)
                              : selectedTagIds.remove(tag.id);
                        });
                      },
                      onDeleted: () async {
                        await tagService.deleteTag(tag.id);
                        if (!mounted) return;
                        setState(() {
                          selectedTagIds.remove(tag.id);
                        });
                      },
                    );
                  }).toList(),
                );
              },
            ),

            const SizedBox(height: 30),

            /// SAVE
            SizedBox(
              width: double.infinity,
              height: 50,
              child: ElevatedButton.icon(
                icon: const Icon(Icons.save),
                label: const Text('Lưu ghi chú'),
                onPressed: saveNote,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
