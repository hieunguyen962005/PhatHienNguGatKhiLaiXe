<img width="1600" alt="demo-app" src="https://github.com/user-attachments/assets/b0756efb-814e-4f31-a8ae-1aa88fa48491" />
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
</head>
<body>
    <h1 align="center">🚨 Hệ thống cảnh báo khi lái xe</h1>
    <p>Dự án <strong>CẢNH BÁO LÁI XE</strong> được phát triển bằng Python, OpenCV, MediaPipe và Pygame. 
    Ứng dụng có khả năng nhận diện khuôn mặt, theo dõi mắt và miệng để phát hiện tình trạng <em>buồn ngủ</em> hoặc <em>ngáp</em>, 
    từ đó phát âm thanh cảnh báo nhằm đảm bảo an toàn cho người lái xe.</p>
    <p align="center">
        <img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python">
        <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-green" alt="OpenCV">
        <img src="https://img.shields.io/badge/MediaPipe-FaceMesh-orange" alt="MediaPipe">
        <img src="https://img.shields.io/badge/PyGame-Audio-red" alt="Pygame">
    </p>

<h2>📋 Mục lục</h2>
    <ul>
        <li><a href="#features">Tính năng chính</a></li>
        <li><a href="#tech">Công nghệ sử dụng</a></li>
        <li><a href="#structure">Cấu trúc dự án</a></li>
        <li><a href="#install">Hướng dẫn cài đặt</a></li>
        <li><a href="#usage">Hướng dẫn sử dụng</a></li>
        <li><a href="#screenshots">Hình ảnh minh họa</a></li>
    </ul>

<h2 id="features">✨ Tính năng chính</h2>
    <ul>
        <li>Phát hiện khuôn mặt bằng <strong>MediaPipe FaceMesh</strong>.</li>
        <li>Tính toán chỉ số EAR (Eye Aspect Ratio) để phát hiện nhắm mắt kéo dài.</li>
        <li>Tính toán chỉ số MAR (Mouth Aspect Ratio) để phát hiện ngáp.</li>
        <li>Âm thanh cảnh báo tự động khi người lái buồn ngủ hoặc ngáp liên tục.</li>
        <li>Hỗ trợ theo dõi nhiều khuôn mặt cùng lúc.</li>
    </ul>

<h2 id="tech">🛠 Công nghệ sử dụng</h2>
    <ul>
        <li><strong>Ngôn ngữ:</strong> Python 3.10+</li>
        <li><strong>Thị giác máy tính:</strong> OpenCV</li>
        <li><strong>Mô hình nhận diện khuôn mặt:</strong> MediaPipe Face Mesh & Face Detection</li>
        <li><strong>Xử lý âm thanh:</strong> Pygame</li>
        <li><strong>Phát hiện buồn ngủ:</strong> Eye Aspect Ratio (EAR)</li>
        <li><strong>Phát hiện ngáp:</strong> Mouth Aspect Ratio (MAR)</li>
    </ul>

<h2 id="structure">📁 Cấu trúc dự án</h2>
    <pre>
DRIVER_ALERT_AI/
├── warning.mp3               # Âm thanh cảnh báo
├── BTL.py                    # File chương trình chính
└── venv/                     # Môi trường ảo
    </pre>

<h2 id="install">🚀 Hướng dẫn cài đặt</h2>
    <ol>
        <li>Clone repository:
        <pre><code>git clone https://github.com/your-repo/BTL.git
cd BTL</code></pre>
        </li>
        <li>Tạo môi trường ảo:
            <pre><code>python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Linux/Mac</code></pre>
        </li>
        <li>Cài đặt thư viện cần thiết:
            <pre><code>pip install opencv-python mediapipe pygame</code></pre>
        </li>
        <li>Chạy chương trình:
            <pre><code>python BTL.py</code></pre>
        </li>
    </ol>

<h2 id="usage">📖 Hướng dẫn sử dụng</h2>
    <ol>
        <li>Mở camera bằng ứng dụng.</li>
        <li>Ngồi đúng vị trí để hệ thống phát hiện khuôn mặt.</li>
        <li>Nếu phát hiện nhắm mắt lâu hoặc ngáp liên tục, hệ thống sẽ phát âm thanh cảnh báo.</li>
        <li>Nhấn <code>ESC</code> để thoát ứng dụng.</li>
    </ol>

<h2 id="screenshots">🖼 Hình ảnh minh họa</h2>
    <p align="center">
        <img src="Ảnh minh họa (2).png" width="700" alt="Nhận diện khuôn mặt & mắt">
    </p>

<h2 id="copyright">© Bản quyền</h2>
    <div align="center">
        <p>© 2025 Nguyễn Trung Hiếu - Nhóm 11-CNTT_17-04, Khoa Công nghệ Thông tin, Đại học Đại Nam.</p>
        <p>Được thực hiện bởi<br>
        <strong>Nhóm 11-CNTT_17-04 tại Đại học Đại Nam</strong></p>
        <p><strong>Email liên hệ:</strong> <a href="mailto:hieutrungngyen962005@gmail.com">hieutrungnguyen962005@gmail.com</a></p>
    </div>
</body>
</html>
