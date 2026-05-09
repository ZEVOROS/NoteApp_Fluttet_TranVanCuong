import 'package:flutter/material.dart';

import '../models/note.dart';
import '../models/tag.dart';
import '../services/tag_service.dart';

class NoteCard extends StatelessWidget {
  final Note note;
  final VoidCallback onTap;

  const NoteCard({
    super.key,
    required this.note,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.only(bottom: 14),
      elevation: 6,
      color: Color(note.color),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(20),
      ),
      shadowColor: Colors.black.withValues(alpha: 0.2),
      child: InkWell(
        borderRadius: BorderRadius.circular(20),
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              /// TITLE
              Text(
                note.title,
                style: const TextStyle(
                  fontSize: 16,
                  fontWeight: FontWeight.bold,
                ),
              ),

              /// CONTENT
              if (note.content.isNotEmpty) ...[
                const SizedBox(height: 6),
                Text(
                  note.content,
                  maxLines: 2,
                  overflow: TextOverflow.ellipsis,
                  style: const TextStyle(
                    color: Colors.black54,
                    fontSize: 14,
                  ),
                ),
              ],

              /// TAGS
              if (note.tagIds.isNotEmpty) ...[
                const SizedBox(height: 10),

                StreamBuilder<List<Tag>>(
                  stream: TagService().getTags(),
                  builder: (context, snapshot) {
                    if (!snapshot.hasData) {
                      return const SizedBox();
                    }

                    final tagMap = {
                      for (final tag in snapshot.data!) tag.id: tag
                    };

                    final tags = note.tagIds
                        .where(tagMap.containsKey)
                        .map((id) => tagMap[id]!)
                        .toList();

                    if (tags.isEmpty) {
                      return const SizedBox();
                    }

                    return Wrap(
                      spacing: 8,
                      runSpacing: 8,
                      children: tags.map((tag) {
                        return Chip(
                          avatar: const Icon(
                            Icons.tag,
                            size: 16,
                            color: Colors.white70,
                          ),
                          label: Text(
                            tag.name,
                            style: const TextStyle(
                              fontSize: 12,
                              color: Colors.white,
                              fontWeight: FontWeight.w500,
                            ),
                          ),
                          backgroundColor: Color(tag.color).withValues(alpha: 0.8),
                          shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(20),
                            side: BorderSide(
                              color: Color(tag.color).withValues(alpha: 0.3),
                              width: 1,
                            ),
                          ),
                          elevation: 2,
                          shadowColor: Colors.black26,
                        );
                      }).toList(),
                    );
                  },
                ),
              ],
            ],
          ),
        ),
      ),
    );
  }
}
