"""
Script to extract Mermaid diagrams from markdown and render them as images
Sơ đồ UML - Ứng dụng NoteApp
"""

import os
import re
import json
import subprocess
from pathlib import Path

class MermaidDiagramRenderer:
    def __init__(self, markdown_file, output_dir='diagrams'):
        self.markdown_file = markdown_file
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.diagrams = []
    
    def read_markdown(self):
        """Read markdown file and extract diagrams"""
        with open(self.markdown_file, 'r', encoding='utf-8') as f:
            content = f.read()
        return content
    
    def extract_diagrams(self, content):
        """Extract all Mermaid diagram blocks from markdown"""
        # Pattern to match mermaid code blocks
        pattern = r'```mermaid\n(.*?)```'
        matches = re.findall(pattern, content, re.DOTALL)
        
        for i, diagram_text in enumerate(matches, 1):
            self.diagrams.append({
                'index': i,
                'content': diagram_text.strip()
            })
        
        print(f"✅ Tìm thấy {len(self.diagrams)} sơ đồ")
        return self.diagrams
    
    def save_mermaid_files(self):
        """Save each diagram as a separate .mmd file"""
        mermaid_dir = self.output_dir / 'mermaid_files'
        mermaid_dir.mkdir(exist_ok=True)
        
        for diagram in self.diagrams:
            filename = mermaid_dir / f'diagram_{diagram["index"]}.mmd'
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(diagram['content'])
            print(f"💾 Lưu: {filename}")
        
        return mermaid_dir
    
    def render_with_mermaid_cli(self, mermaid_dir):
        """
        Render diagrams using mermaid-cli (mmdc)
        Prerequisites: npm install -g @mermaid-js/mermaid-cli
        """
        try:
            for diagram in self.diagrams:
                input_file = mermaid_dir / f'diagram_{diagram["index"]}.mmd'
                output_file = self.output_dir / f'diagram_{diagram["index"]}.svg'
                output_png = self.output_dir / f'diagram_{diagram["index"]}.png'
                
                # Try to render as SVG
                cmd_svg = f'mmdc -i "{input_file}" -o "{output_file}"'
                print(f"🎨 Rendering: diagram_{diagram['index']}.svg...")
                
                result = subprocess.run(cmd_svg, shell=True, capture_output=True, text=True)
                if result.returncode == 0:
                    print(f"✅ SVG: {output_file}")
                else:
                    print(f"⚠️ Không thể render SVG: {result.stderr}")
                    print("💡 Cài đặt mermaid-cli: npm install -g @mermaid-js/mermaid-cli")
                    
        except Exception as e:
            print(f"❌ Lỗi: {e}")
    
    def generate_html_preview(self):
        """Generate HTML file to preview all diagrams"""
        html_file = self.output_dir / 'preview.html'
        
        html_content = """<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NoteApp - UML Diagrams Preview</title>
    <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 20px;
            color: #333;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        h1 {
            text-align: center;
            color: #667eea;
            margin-bottom: 30px;
        }
        h2 {
            color: #764ba2;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
            margin-top: 40px;
        }
        .diagram-container {
            background: #f8f9fa;
            border: 1px solid #dee2e6;
            border-radius: 8px;
            padding: 20px;
            margin: 20px 0;
            overflow-x: auto;
        }
        .mermaid {
            display: flex;
            justify-content: center;
        }
        .info {
            background: #e7f3ff;
            border-left: 4px solid #667eea;
            padding: 15px;
            margin: 20px 0;
            border-radius: 4px;
        }
        footer {
            text-align: center;
            margin-top: 40px;
            color: #999;
            font-size: 12px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🗂️ NoteApp - Sơ đồ UML</h1>
        <div class="info">
            <p><strong>Ứng dụng:</strong> NoteApp v1.0 | <strong>Ngày:</strong> 09/05/2026</p>
        </div>
"""
        
        diagram_names = [
            "1️⃣ Use Case Diagram",
            "2️⃣ Activity Diagram - Đăng nhập",
            "3️⃣ Activity Diagram - Tạo Ghi Chú",
            "4️⃣ Class Diagram",
            "5️⃣ Data Flow Diagram",
            "6️⃣ Sequence Diagram - Tạo Ghi Chú"
        ]
        
        with open(self.markdown_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        diagrams = re.findall(r'```mermaid\n(.*?)```', content, re.DOTALL)
        
        for i, (name, diagram) in enumerate(zip(diagram_names, diagrams), 1):
            html_content += f"""
        <h2>{name}</h2>
        <div class="diagram-container">
            <div class="mermaid">
{diagram}
            </div>
        </div>
"""
        
        html_content += """
        <footer>
            <p>Generated by render_diagrams.py | Mermaid Diagram Preview</p>
        </footer>
    </div>
    <script>
        mermaid.initialize({ startOnLoad: true, theme: 'default' });
        mermaid.contentLoaded();
    </script>
</body>
</html>
"""
        
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"\n✅ Tạo file HTML preview: {html_file}")
        return str(html_file)
    
    def print_summary(self):
        """Print summary of extracted diagrams"""
        print("\n" + "="*50)
        print("📊 DANH SÁCH CÁC SƠ ĐỒ")
        print("="*50)
        
        diagram_names = [
            "Use Case Diagram",
            "Activity Diagram - Đăng nhập",
            "Activity Diagram - Tạo Ghi Chú",
            "Class Diagram",
            "Data Flow Diagram",
            "Sequence Diagram - Tạo Ghi Chú"
        ]
        
        for i, (diagram, name) in enumerate(zip(self.diagrams, diagram_names), 1):
            lines = diagram['content'].count('\n')
            print(f"\n[{i}] {name}")
            print(f"    Lines: {lines + 1}")
            print(f"    Type: {diagram['content'].split()[0]}")
    
    def run(self):
        """Main execution"""
        print("🚀 Bắt đầu xử lý sơ đồ...\n")
        
        # Read and extract
        content = self.read_markdown()
        self.extract_diagrams(content)
        
        # Save mermaid files
        mermaid_dir = self.save_mermaid_files()
        
        # Print summary
        self.print_summary()
        
        # Try rendering with mermaid-cli
        print("\n" + "="*50)
        print("🎨 Thử render với mermaid-cli...")
        print("="*50)
        self.render_with_mermaid_cli(mermaid_dir)
        
        # Generate HTML preview
        print("\n" + "="*50)
        print("📄 Tạo HTML preview...")
        print("="*50)
        html_file = self.generate_html_preview()
        
        print("\n" + "="*50)
        print("✨ HOÀN THÀNH!")
        print("="*50)
        print(f"📁 Thư mục output: {self.output_dir.absolute()}")
        print(f"🌐 Mở file HTML: {html_file}")
        print("\n💡 Để render sang PNG/SVG, cài đặt:")
        print("   npm install -g @mermaid-js/mermaid-cli")


if __name__ == "__main__":
    # Path to your markdown file
    markdown_file = r"c:\Users\AsusGaming\StudioProjects\noteapp\NoteApp_UML_Diagrams.md"
    
    # Create renderer
    renderer = MermaidDiagramRenderer(
        markdown_file=markdown_file,
        output_dir='diagrams'
    )
    
    # Run
    renderer.run()
