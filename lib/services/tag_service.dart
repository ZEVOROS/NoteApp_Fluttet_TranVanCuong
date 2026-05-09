import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import '../models/tag.dart';

class TagService {
  final _db = FirebaseFirestore.instance;

  CollectionReference get _ref {
    final uid = FirebaseAuth.instance.currentUser!.uid;
    return _db.collection('users').doc(uid).collection('tags');
  }

  Stream<List<Tag>> getTags() {
    return _ref.snapshots().map(
          (snap) => snap.docs
          .map((d) => Tag.fromMap(d.id, d.data() as Map<String, dynamic>))
          .toList(),
    );
  }

  Future<String> addTag(String name, int color) async {
    final doc = await _ref.add({
      'name': name,
      'color': color,
      'createdAt': Timestamp.now(),
    });
    return doc.id;
  }
  Future<void> updateTag(String id, String name, int color) {
    return _ref.doc(id).update({
      'name': name,
      'color': color,
    });
  }

  Future<void> deleteTag(String id) {
    return _ref.doc(id).delete();
  }
}
