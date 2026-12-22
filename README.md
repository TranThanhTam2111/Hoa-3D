# 🌸 Hoa 3D

**[Tải Hoa-3D.exe cho Windows 64-bit](https://github.com/TranThanhTam2111/Hoa-3D/releases/latest/download/Hoa-3D.exe)**

Nhấp đúp vào tệp vừa tải và đợi vài giây để bó hoa hiện ra. Không cần cài Python hay VS Code. Máy cần hỗ trợ OpenGL 3.3. Bản này chưa có chữ ký số.

Kéo chuột để xoay bó hoa, cuộn để nhìn rõ những chữ tạo nên từng cánh hoa. Nhấn **Space** để tạm dừng, **R** để xem lại hoặc **Esc** để thoát.

<img src="preview.png" width="420" alt="Bó hoa hồng và hoa ly ghép từ chữ, với bướm xanh">

## Chạy từ mã nguồn

Dùng Python 3.13 và mở terminal trong thư mục dự án.

```powershell
python -m pip install -r requirements.txt
python hoa.py
```

## Đóng gói trên Windows

```powershell
python -m pip install pyinstaller
python -m PyInstaller --onefile --windowed --name Hoa-3D --collect-all pyglet hoa.py
```

Lấy cảm hứng từ [video của @halilcolak.dev](https://www.tiktok.com/@halilcolak.dev/video/7720131874131102984).
