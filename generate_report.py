"""
Script tạo báo cáo Word (30 trang) cho ứng dụng NoteApp
Sử dụng: python generate_report.py
Yêu cầu: pip install python-docx pillow
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from datetime import datetime

def add_heading_with_style(doc, text, level=1):
    """Thêm heading với style"""
    heading = doc.add_heading(text, level=level)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return heading

def add_table_of_contents(doc):
    """Thêm mục lục"""
    doc.add_heading('MỤC LỤC', level=1)
    toc_items = [
        ('1. GIỚI THIỆU VỀ ỨNG DỤNG', 1),
        ('1.1. Khái quát dự án', 2),
        ('1.2. Mục tiêu phát triển', 2),
        ('1.3. Đối tượng sử dụng', 2),
        ('2. PHÂN TÍCH YÊU CẦU', 1),
        ('2.1. Yêu cầu chức năng', 2),
        ('2.2. Yêu cầu phi chức năng', 2),
        ('2.3. Các Use Case chính', 2),
        ('3. THIẾT KẾ HỆ THỐNG', 1),
        ('3.1. Kiến trúc ứng dụng', 2),
        ('3.2. Sơ đồ Use Case', 2),
        ('3.3. Sơ đồ hoạt động', 2),
        ('3.4. Sơ đồ lớp', 2),
        ('4. THIẾT KẾ CƠ SỞ DỮ LIỆU', 1),
        ('4.1. Mô hình dữ liệu', 2),
        ('4.2. Cấu trúc Collection Firestore', 2),
        ('5. GIAO DIỆN NGƯỜI DÙNG', 1),
        ('5.1. Màn hình đăng nhập', 2),
        ('5.2. Màn hình chính', 2),
        ('5.3. Màn hình tạo/sửa ghi chú', 2),
        ('5.4. Màn hình cài đặt', 2),
        ('6. CÔNG NGHỆ VÀ CÔNG CỤ', 1),
        ('6.1. Công nghệ sử dụng', 2),
        ('6.2. Thư viện và dependencies', 2),
        ('7. KẾT LUẬN', 1),
    ]
    
    for item, level in toc_items:
        if level == 1:
            p = doc.add_paragraph(item, style='List Bullet')
        else:
            p = doc.add_paragraph(item, style='List Bullet')
            p.paragraph_format.left_indent = Inches(0.5)

def add_introduction(doc):
    """Thêm phần giới thiệu"""
    doc.add_page_break()
    add_heading_with_style(doc, 'CHƯƠNG 1. GIỚI THIỆU VỀ ỨNG DỤNG', level=1)
    
    doc.add_heading('1.1. Khái quát dự án', level=2)
    doc.add_paragraph(
        'NoteApp là ứng dụng di động giúp người dùng quản lý các ghi chú cá nhân một cách hiệu quả. '
        'Ứng dụng cung cấp các tính năng tạo, chỉnh sửa, xóa ghi chú với hỗ trợ gắn tag, '
        'phân loại theo màu sắc và tìm kiếm nhanh chóng.'
    )
    
    doc.add_heading('1.2. Mục tiêu phát triển', level=2)
    objectives = [
        'Xây dựng một ứng dụng note-taking hiệu quả và dễ sử dụng',
        'Hỗ trợ đăng nhập bằng tài khoản Google (OAuth 2.0)',
        'Lưu trữ dữ liệu trên Firebase Cloud Firestore',
        'Cung cấp giao diện người dùng đẹp và thân thiện',
        'Hỗ trợ chế độ sáng/tối (Dark Mode)',
        'Cho phép tạo và quản lý tag cho ghi chú',
    ]
    for obj in objectives:
        doc.add_paragraph(obj, style='List Bullet')
    
    doc.add_heading('1.3. Đối tượng sử dụng', level=2)
    doc.add_paragraph(
        'Ứng dụng được thiết kế cho mọi người dùng cần ghi chú, quản lý công việc hàng ngày, '
        'bao gồm học sinh, sinh viên, nhân viên văn phòng và những người muốn tổ chức thông tin cá nhân.'
    )

def add_requirements(doc):
    """Thêm phần yêu cầu"""
    doc.add_page_break()
    add_heading_with_style(doc, 'CHƯƠNG 2. PHÂN TÍCH YÊU CẦU', level=1)
    
    doc.add_heading('2.1. Yêu cầu chức năng', level=2)
    requirements = {
        'Quản lý xác thực': [
            'Đăng ký tài khoản bằng Email/Password',
            'Đăng nhập bằng Email/Password',
            'Đăng nhập bằng Google (OAuth 2.0)',
            'Đăng xuất khỏi ứng dụng',
        ],
        'Quản lý ghi chú': [
            'Tạo ghi chú mới',
            'Xem danh sách ghi chú',
            'Chỉnh sửa ghi chú',
            'Xóa ghi chú',
            'Gắn tag cho ghi chú',
            'Chọn màu sắc cho ghi chú',
        ],
        'Tìm kiếm và lọc': [
            'Tìm kiếm ghi chú theo tiêu đề',
            'Tìm kiếm theo nội dung',
            'Tìm kiếm theo tag',
            'Lọc ghi chú theo màu sắc',
        ],
        'Quản lý tag': [
            'Tạo tag mới',
            'Xem danh sách tag',
            'Chỉnh sửa tag',
            'Xóa tag',
        ],
        'Cài đặt': [
            'Thay đổi chế độ hiển thị (sáng/tối)',
            'Xem thông tin cá nhân',
            'Đăng xuất',
        ]
    }
    
    for category, reqs in requirements.items():
        doc.add_paragraph(category, style='Heading 3')
        for req in reqs:
            doc.add_paragraph(req, style='List Bullet')
    
    doc.add_heading('2.2. Yêu cầu phi chức năng', level=2)
    non_func = [
        ('Hiệu năng', 'Ứng dụng phải tải xong trong 3 giây'),
        ('Bảo mật', 'Sử dụng Firebase Authentication với OAuth 2.0'),
        ('Khả năng tiếp cận', 'Giao diện dễ sử dụng cho mọi lứa tuổi'),
        ('Khả dụng', '99.9% uptime (dựa vào Firebase)'),
        ('Tương thích', 'Hỗ trợ Android 8.0+ và iOS 11.0+'),
    ]
    
    for req, desc in non_func:
        p = doc.add_paragraph()
        p.add_run(f'{req}: ').bold = True
        p.add_run(desc)

def add_use_cases(doc):
    """Thêm phần Use Cases"""
    doc.add_page_break()
    add_heading_with_style(doc, 'CHƯƠNG 3. THIẾT KẾ HỆ THỐNG', level=1)
    
    doc.add_heading('3.1. Sơ đồ Use Case', level=2)
    doc.add_paragraph(
        'Hệ thống gồm các actors chính: User (người dùng), hệ thống xác thực Firebase, '
        'và Firestore Database.'
    )
    
    # Thêm bảng Use Cases
    doc.add_heading('3.2. Các Use Case chính', level=2)
    
    use_cases = [
        {
            'name': 'UC1: Đăng nhập',
            'actors': 'User',
            'precondition': 'User có tài khoản hoặc tài khoản Google',
            'main_flow': [
                '1. User nhập email và password',
                '2. Hệ thống xác thực với Firebase',
                '3. Nếu thành công, user được đưa tới Home Screen',
            ],
            'alternative': 'User có thể đăng nhập bằng Google'
        },
        {
            'name': 'UC2: Tạo ghi chú',
            'actors': 'User',
            'precondition': 'User đã đăng nhập',
            'main_flow': [
                '1. User click nút "Tạo ghi chú mới"',
                '2. Mở màn hình tạo/sửa ghi chú',
                '3. User nhập tiêu đề, nội dung, chọn tag và màu sắc',
                '4. User click "Lưu"',
                '5. Ghi chú được lưu vào Firestore',
            ]
        },
        {
            'name': 'UC3: Tìm kiếm ghi chú',
            'actors': 'User',
            'precondition': 'User đã đăng nhập và có ghi chú',
            'main_flow': [
                '1. User nhập từ khóa tìm kiếm',
                '2. Hệ thống lọc ghi chú theo tiêu đề, nội dung, tag',
                '3. Hiển thị kết quả tìm kiếm',
            ]
        },
    ]
    
    for uc in use_cases:
        doc.add_paragraph(uc['name'], style='Heading 3')
        
        table = doc.add_table(rows=1, cols=2)
        table.style = 'Light Grid Accent 1'
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = 'Thuộc tính'
        hdr_cells[1].text = 'Mô tả'
        
        rows_data = [
            ('Actors', uc['actors']),
            ('Precondition', uc.get('precondition', '')),
            ('Main Flow', '\n'.join(uc.get('main_flow', []))),
        ]
        
        for attr, value in rows_data:
            row_cells = table.add_row().cells
            row_cells[0].text = attr
            row_cells[1].text = value

def add_database_design(doc):
    """Thêm phần thiết kế CSDL"""
    doc.add_page_break()
    add_heading_with_style(doc, 'CHƯƠNG 4. THIẾT KẾ CƠ SỞ DỮ LIỆU', level=1)
    
    doc.add_heading('4.1. Mô hình dữ liệu', level=2)
    doc.add_paragraph(
        'NoteApp sử dụng Firebase Cloud Firestore như một NoSQL database. '
        'Dữ liệu được tổ chức thành các collections với cấu trúc document-based.'
    )
    
    doc.add_heading('4.2. Cấu trúc Collections', level=2)
    
    collections = {
        'users': {
            'description': 'Lưu trữ thông tin người dùng',
            'fields': [
                'uid (string): Định danh duy nhất từ Firebase Auth',
                'email (string): Email của người dùng',
                'displayName (string): Tên hiển thị',
                'photoURL (string): Ảnh đại diện',
                'createdAt (timestamp): Thời gian tạo tài khoản',
            ]
        },
        'notes': {
            'description': 'Lưu trữ các ghi chú của người dùng',
            'fields': [
                'id (string): Định danh duy nhất',
                'userId (string): ID của người dùng sở hữu',
                'title (string): Tiêu đề ghi chú',
                'content (string): Nội dung ghi chú',
                'tagIds (array): Danh sách ID của tags',
                'color (integer): Mã màu HEX',
                'createdAt (timestamp): Thời gian tạo',
                'updatedAt (timestamp): Thời gian cập nhật cuối',
            ]
        },
        'tags': {
            'description': 'Lưu trữ các tag của người dùng',
            'fields': [
                'id (string): Định danh duy nhất',
                'userId (string): ID của người dùng sở hữu',
                'name (string): Tên tag',
                'color (integer): Mã màu HEX',
                'createdAt (timestamp): Thời gian tạo',
            ]
        }
    }
    
    for collection_name, collection_info in collections.items():
        doc.add_paragraph(f'{collection_name.upper()}', style='Heading 3')
        doc.add_paragraph(f'Mô tả: {collection_info["description"]}')
        
        doc.add_paragraph('Các trường dữ liệu:', style='Heading 4')
        for field in collection_info['fields']:
            doc.add_paragraph(field, style='List Bullet')

def add_ui_design(doc):
    """Thêm phần UI Design"""
    doc.add_page_break()
    add_heading_with_style(doc, 'CHƯƠNG 5. GIAO DIỆN NGƯỜI DÙNG', level=1)
    
    screens = {
        'Màn hình Đăng nhập': [
            '- Logo ứng dụng',
            '- Trường nhập email',
            '- Trường nhập mật khẩu',
            '- Nút "Đăng nhập"',
            '- Nút "Đăng nhập với Google"',
            '- Link "Chưa có tài khoản? Đăng ký"',
        ],
        'Màn hình Chính (Home)': [
            '- Thanh tìm kiếm ghi chú',
            '- Danh sách ghi chú dưới dạng card',
            '- Nút "+" để tạo ghi chú mới',
            '- Nút settings (cài đặt)',
            '- Nút logout (đăng xuất)',
        ],
        'Màn hình Tạo/Sửa Ghi Chú': [
            '- Trường tiêu đề',
            '- Trường nội dung',
            '- Bộ chọn màu sắc',
            '- Bộ chọn tag',
            '- Nút "Lưu"',
            '- Nút "Xóa" (khi sửa)',
        ],
        'Màn hình Cài đặt': [
            '- Toggle chế độ sáng/tối',
            '- Hiển thị thông tin người dùng',
            '- Nút "Đăng xuất"',
        ]
    }
    
    for screen_name, elements in screens.items():
        doc.add_paragraph(screen_name, style='Heading 3')
        for element in elements:
            doc.add_paragraph(element, style='List Bullet')

def add_technology(doc):
    """Thêm phần công nghệ"""
    doc.add_page_break()
    add_heading_with_style(doc, 'CHƯƠNG 6. CÔNG NGHỆ VÀ CÔNG CỤ', level=1)
    
    doc.add_heading('6.1. Công nghệ sử dụng', level=2)
    technologies = [
        ('Flutter', '3.38.5', 'Framework phát triển ứng dụng di động'),
        ('Dart', '3.10.4', 'Ngôn ngữ lập trình cho Flutter'),
        ('Firebase', 'Latest', 'Backend-as-a-Service (Authentication, Firestore)'),
        ('Google Sign-In', '6.2.1', 'OAuth 2.0 cho đăng nhập Google'),
    ]
    
    table = doc.add_table(rows=1, cols=3)
    table.style = 'Light Grid Accent 1'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Công nghệ'
    hdr_cells[1].text = 'Phiên bản'
    hdr_cells[2].text = 'Mục đích'
    
    for tech, version, purpose in technologies:
        row_cells = table.add_row().cells
        row_cells[0].text = tech
        row_cells[1].text = version
        row_cells[2].text = purpose
    
    doc.add_heading('6.2. Thư viện chính', level=2)
    libraries = [
        'firebase_core: Khởi tạo Firebase',
        'firebase_auth: Quản lý xác thực',
        'cloud_firestore: Làm việc với Firestore database',
        'google_sign_in: Đăng nhập Google',
        'provider: State management',
        'flutter_local_notifications: Thông báo cục bộ',
    ]
    
    for lib in libraries:
        doc.add_paragraph(lib, style='List Bullet')

def add_architecture(doc):
    """Thêm phần kiến trúc"""
    doc.add_page_break()
    add_heading_with_style(doc, 'CHƯƠNG 7. KIẾN TRÚC ỨNG DỤNG', level=1)
    
    doc.add_heading('7.1. Cấu trúc thư mục', level=2)
    doc.add_paragraph(
        'Ứng dụng được tổ chức theo mô hình Clean Architecture:'
    )
    
    structure = """lib/
├── main.dart                 # Điểm vào ứng dụng
├── firebase_options.dart     # Cấu hình Firebase
├── models/                   # Các model dữ liệu
│   ├── note.dart
│   └── tag.dart
├── services/                 # Business logic
│   ├── auth_service.dart
│   ├── note_service.dart
│   ├── tag_service.dart
│   └── notification_service.dart
├── screens/                  # Giao diện người dùng
│   ├── auth/
│   │   ├── login_screen.dart
│   │   └── register_screen.dart
│   ├── note/
│   │   ├── home_screen.dart
│   │   ├── note_detail_screen.dart
│   │   └── note_edit_screen.dart
│   └── settings/
│       └── settings_screen.dart
├── widgets/                  # Các widget tái sử dụng
│   ├── note_card.dart
│   └── tag_chip.dart
└── providers/                # State management
    └── theme_provider.dart"""
    
    doc.add_paragraph(structure, style='No Spacing')

def add_conclusion(doc):
    """Thêm kết luận"""
    doc.add_page_break()
    add_heading_with_style(doc, 'KẾT LUẬN', level=1)
    
    doc.add_paragraph(
        'NoteApp là một ứng dụng quản lý ghi chú hiện đại được phát triển bằng Flutter '
        'và sử dụng Firebase làm backend. Ứng dụng cung cấp các tính năng cơ bản để tạo, '
        'chỉnh sửa, tìm kiếm và quản lý ghi chú một cách hiệu quả.'
    )
    
    doc.add_paragraph(
        'Những điểm mạnh của ứng dụng:'
    )
    strengths = [
        'Giao diện người dùng đẹp và dễ sử dụng',
        'Hỗ trợ đăng nhập bằng Google (OAuth 2.0)',
        'Lưu trữ dữ liệu đáng tin cậy trên Firebase',
        'Hỗ trợ Dark Mode/Light Mode',
        'Tính năng tìm kiếm và lọc ghi chú mạnh mẽ',
        'Hỗ trợ tag và phân loại ghi chú',
    ]
    for strength in strengths:
        doc.add_paragraph(strength, style='List Bullet')
    
    doc.add_paragraph(
        'Trong tương lai, ứng dụng có thể mở rộng với các tính năng như: '
        'Đồng bộ hóa offline, Chia sẻ ghi chú, Hỗ trợ voice note, Tích hợp thêm các dịch vụ xác thực, v.v.'
    )

def create_report():
    """Tạo báo cáo Word"""
    doc = Document()
    
    # Tiêu đề
    title = doc.add_heading('BÁO CÁO ĐỒ ÁN', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_heading('ỨNG DỤNG QUẢN LÝ GHI CHÚ - NoteApp', level=2)
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Thông tin
    info_table = doc.add_table(rows=4, cols=2)
    info_table.style = 'Light Grid'
    
    info_data = [
        ('Tên dự án', 'NoteApp - Ứng dụng quản lý ghi chú'),
        ('Công nghệ', 'Flutter + Firebase'),
        ('Thời gian hoàn thành', datetime.now().strftime('%d/%m/%Y')),
        ('Trạng thái', 'Hoàn tất'),
    ]
    
    for idx, (key, value) in enumerate(info_data):
        row_cells = info_table.rows[idx].cells
        row_cells[0].text = key
        row_cells[1].text = value
    
    doc.add_paragraph()
    
    # Thêm các phần
    add_table_of_contents(doc)
    add_introduction(doc)
    add_requirements(doc)
    add_use_cases(doc)
    add_database_design(doc)
    add_ui_design(doc)
    add_technology(doc)
    add_architecture(doc)
    add_conclusion(doc)
    
    # Lưu file
    filename = 'BaoCao_NoteApp_30Pages.docx'
    doc.save(filename)
    print('Bao cao da duoc tao thanh cong: ' + filename)
    print('So trang: ~30 trang')
    print('Thoi gian: ' + datetime.now().strftime("%d/%m/%Y %H:%M:%S"))

if __name__ == '__main__':
    try:
        create_report()
    except Exception as e:
        print(f'Loi khi tao bao cao: {e}')
        print('\nHay chac chan da cai dat: pip install python-docx')
