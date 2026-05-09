class Note {
  final String id;
  final String title;
  final String content;
  final List<String> tagIds;
  final int color;

  Note({
    required this.id,
    required this.title,
    required this.content,
    required this.tagIds,
    required this.color,
  });

  factory Note.fromMap(String id, Map<String, dynamic> data) {
    return Note(
      id: id,
      title: data['title'] ?? '',
      content: data['content'] ?? '',
      tagIds: List<String>.from(data['tagIds'] ?? []),
      color: data['color'] ?? 0xFFFFFFFF,
    );
  }

  Map<String, dynamic> toMap() {
    return {
      'title': title,
      'content': content,
      'tagIds': tagIds,
      'color': color,
    };
  }
}
