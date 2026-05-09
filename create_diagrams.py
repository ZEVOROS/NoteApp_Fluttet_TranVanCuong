"""
Tạo file Markdown với sơ đồ UML (Mermaid) cho NoteApp
Có thể mở file này trên https://mermaid.live để xem sơ đồ
"""

# UC Diagram Content
UC_DIAGRAM = """graph TB
    Actor[👤 User/Người dùng]
    Firebase[🔐 Firebase Auth]
    Firestore[(📊 Firestore DB)]
    
    Actor -->|1. Đăng ký/Đăng nhập| UC1["UC1: Xác thực người dùng"]
    UC1 --> Firebase
    
    Actor -->|2. Quản lý ghi chú| UC2["UC2: Tạo ghi chú mới"]
    UC2 --> Firestore
    
    Actor -->|3. Quản lý ghi chú| UC3["UC3: Xem ghi chú"]
    UC3 --> Firestore
    
    Actor -->|4. Quản lý ghi chú| UC4["UC4: Chỉnh sửa ghi chú"]
    UC4 --> Firestore
    
    Actor -->|5. Quản lý ghi chú| UC5["UC5: Xóa ghi chú"]
    UC5 --> Firestore
    
    Actor -->|6. Tìm kiếm| UC6["UC6: Tìm kiếm ghi chú"]
    UC6 --> Firestore
    
    Actor -->|7. Quản lý tag| UC7["UC7: Quản lý tag"]
    UC7 --> Firestore
    
    Actor -->|8. Cài đặt| UC8["UC8: Thay đổi giao diện"]
"""

# Activity Diagram - Đăng nhập
LOGIN_ACTIVITY = """stateDiagram-v2
    [*] --> Start: Người dùng mở app
    Start --> CheckAuth: Kiểm tra trạng thái xác thực
    CheckAuth --> Loggedin: Đã đăng nhập
    CheckAuth --> LoginScreen: Chưa đăng nhập
    
    LoginScreen --> InputEmail: Nhập email/password
    InputEmail --> CheckEmail: Xác thực email
    CheckEmail --> InputPassword: Nhập mật khẩu
    InputPassword --> CheckPassword: Xác thực mật khẩu
    CheckPassword --> Success: Thành công
    CheckPassword --> Error: Thất bại
    Error --> InputEmail
    
    Success --> GoogleLogin: Hoặc đăng nhập Google
    GoogleLogin --> GoogleAuth: Xác thực với Google
    GoogleAuth --> Loggedin
    
    Loggedin --> HomeScreen: Đưa tới Home Screen
    HomeScreen --> [*]
"""

# Activity Diagram - Tạo ghi chú
CREATE_NOTE_ACTIVITY = """stateDiagram-v2
    [*] --> OpenApp: Mở ứng dụng
    OpenApp --> HomeScreen: Vào Home Screen
    HomeScreen --> ClickAdd: Click nút Tạo
    ClickAdd --> EditScreen: Mở màn hình chỉnh sửa
    
    EditScreen --> InputTitle: Nhập tiêu đề
    InputTitle --> InputContent: Nhập nội dung
    InputContent --> SelectColor: Chọn màu sắc
    SelectColor --> SelectTag: Chọn tag
    SelectTag --> ReviewNote: Xem lại ghi chú
    ReviewNote --> Decision: Có lưu không?
    
    Decision --> Save: Người dùng click Lưu
    Save --> Validate: Kiểm tra dữ liệu
    Validate --> Upload: Upload lên Firestore
    Upload --> Success: Thành công
    Success --> HomeScreen
    
    Decision --> Discard: Người dùng click Hủy
    Discard --> HomeScreen
    
    Validate --> ErrorValidate: Dữ liệu không hợp lệ
    ErrorValidate --> EditScreen
    
    Upload --> ErrorUpload: Lỗi upload
    ErrorUpload --> EditScreen
    
    HomeScreen --> [*]
"""

# Class Diagram
CLASS_DIAGRAM = """classDiagram
    class Note {
        +String id
        +String title
        +String content
        +List<String> tagIds
        +int color
        +fromMap(String, Map) Note
        +toMap() Map
    }
    
    class Tag {
        +String id
        +String name
        +int color
        +fromMap(String, Map) Tag
    }
    
    class User {
        +String uid
        +String email
        +String displayName
        +String photoURL
        +DateTime createdAt
    }
    
    class AuthService {
        -FirebaseAuth _auth
        +register(String, String) void
        +login(String, String) void
        +signInWithGoogle() UserCredential
        +logout() void
    }
    
    class NoteService {
        -Firestore _db
        +getNotes() Stream<List<Note>>
        +createNote(Note) void
        +updateNote(Note) void
        +deleteNote(String) void
        +searchNotes(String) List<Note>
    }
    
    class TagService {
        -Firestore _db
        +getTags() Stream<List<Tag>>
        +createTag(Tag) void
        +updateTag(Tag) void
        +deleteTag(String) void
    }
    
    User "1" -- "*" Note: owns
    Note "*" -- "*" Tag: uses
    AuthService -- User: manages
    NoteService -- Note: crud
    TagService -- Tag: crud
"""

# Data Flow Diagram
DATA_FLOW = """graph LR
    User["👤 User"] -->|Input| App["📱 Flutter App"]
    App -->|Firebase Auth| Auth["🔐 Firebase Authentication"]
    Auth -->|Token| App
    App -->|Firestore API| DB["📊 Firestore Database"]
    DB -->|Data| App
    App -->|Display| User
    
    style User fill:#e1f5ff
    style App fill:#f3e5f5
    style Auth fill:#fff3e0
    style DB fill:#e8f5e9
"""

# Sequence Diagram - Tạo ghi chú
SEQUENCE_DIAGRAM = """sequenceDiagram
    participant User as 👤 User
    participant UI as 📱 UI (Flutter)
    participant Service as 🔧 NoteService
    participant Firestore as 📊 Firestore
    
    User->>UI: Click "Tạo ghi chú mới"
    UI->>UI: Mở màn hình chỉnh sửa
    
    User->>UI: Nhập tiêu đề, nội dung, chọn tag, màu sắc
    UI->>UI: Hiển thị preview
    
    User->>UI: Click "Lưu"
    UI->>Service: createNote(Note)
    Service->>Service: Validate dữ liệu
    
    alt Validation Success
        Service->>Firestore: Add document
        Firestore->>Service: Success with ID
        Service->>UI: Return success
        UI->>User: Hiển thị ghi chú mới
    else Validation Failed
        Service->>UI: Return error
        UI->>User: Hiển thị thông báo lỗi
    end
"""

FULL_CONTENT = f"""# Sơ đồ UML - Ứng dụng NoteApp

## 1. Use Case Diagram

```mermaid
{UC_DIAGRAM}
```

## 2. Activity Diagram - Đăng nhập

```mermaid
{LOGIN_ACTIVITY}
```

## 3. Activity Diagram - Tạo Ghi Chú

```mermaid
{CREATE_NOTE_ACTIVITY}
```

## 4. Class Diagram

```mermaid
{CLASS_DIAGRAM}
```

## 5. Data Flow Diagram

```mermaid
{DATA_FLOW}
```

## 6. Sequence Diagram - Tạo Ghi Chú

```mermaid
{SEQUENCE_DIAGRAM}
```

---

## Hướng dẫn xem sơ đồ

1. **Trực tuyến**: Sao chép nội dung markdown vào https://mermaid.live
2. **Trong VS Code**: Cài đặt extension "Markdown Preview Mermaid Support"
3. **Chuyển đổi sang hình ảnh**: 
   - Sử dụng https://mermaid.live/edit
   - Export as SVG/PNG/PDF

## Giải thích từng sơ đồ

### UC Diagram
- Hiển thị tất cả các use case của ứng dụng
- User tương tác với hệ thống thông qua 8 use case chính
- Hệ thống kết nối với Firebase (Auth) và Firestore (Database)

### Activity Diagram - Đăng nhập
- Luồng xác thực người dùng
- Hỗ trợ 2 phương thức: Email/Password và Google OAuth
- Xử lý lỗi khi xác thực thất bại

### Activity Diagram - Tạo Ghi Chú
- Luồng tạo ghi chú mới
- Kiểm tra dữ liệu trước khi lưu
- Xử lý lỗi upload lên Firestore

### Class Diagram
- Mô tả các lớp chính trong ứng dụng
- Mối quan hệ giữa User, Note, Tag
- Các services: AuthService, NoteService, TagService

### Data Flow Diagram
- Luồng dữ liệu từ User đến Database
- Firebase Authentication xác thực người dùng
- Firestore lưu trữ tất cả dữ liệu

### Sequence Diagram
- Chi tiết từng bước khi tạo ghi chú
- Tương tác giữa các component
- Xử lý lỗi trong quy trình

---

Generated: Ngày 09/05/2026
Application: NoteApp v1.0
"""

if __name__ == '__main__':
    with open('NoteApp_UML_Diagrams.md', 'w', encoding='utf-8') as f:
        f.write(FULL_CONTENT)
    print("File UML diagrams da duoc tao: NoteApp_UML_Diagrams.md")
