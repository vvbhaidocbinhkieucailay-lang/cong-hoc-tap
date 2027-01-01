# Cổng học tập Sinh học Thầy Hai

Website tĩnh chạy trên GitHub Pages tại tên miền `thayhai.io.vn`.

- Giáo viên: Võ Văn Bé Hai – Trường THPT Đốc Binh Kiều – Cai Lậy.
- Các khu: `/10/`, `/11/`, `/12/`, `/hsg/`, `/thi/`, `/lab/`, `/english/`.
- Danh sách học liệu nằm trong `cong-cu/du-lieu.json`. Sau khi sửa tệp này, chạy `python3 cong-cu/tao_trang.py` để tạo lại các trang.
- Cổng chỉ dẫn liên kết tới các website cũ, không sao chép và không đổi đường dẫn của chúng.
- Kho này công khai: không đưa danh sách học sinh, điểm, mật khẩu hay khóa bí mật vào đây.
- Tệp `CNAME` gắn tên miền; không xóa.

## Sinh học 11 – học kì II (bản thử nghiệm)

- Dữ liệu 10 bài lí thuyết: `cong-cu/sinh11/bai-NN.json` (bài 17, 18, 19, 20, 22, 24, 25, 27, 28, 29; không gồm bài thực hành 21, 23, 26).
- Tạo lại toàn bộ trang: chạy `python3 cong-cu/tao_trang.py` tại thư mục gốc.
- Câu tự kiểm tra chạy ngay trên trình duyệt (`assets/bai-hoc.js`), không lưu và không gửi dữ liệu.
- Nội dung tóm tắt theo SGK Kết nối tri thức, đang chờ giáo viên rà soát.

## Sinh học 10 · học kì II

- Dữ liệu bài học: `cong-cu/sinh10/bai-NN.json` (8 bài lí thuyết: 16, 17, 19, 20, 21, 22, 24, 25; 57 câu tự kiểm tra, mỗi bài có câu hỏi vận dụng).
- Trang sinh ra: `/10/bai-NN/`, danh sách ở `/10/`. Bài thực hành 18 và 23 học trên lớp, không đưa lên trang.
- Nguồn: sách giáo khoa Sinh học 10, Kết nối tri thức với cuộc sống. Trang chỉ ghi số trang và tên hình, không đăng trang sách hay hình trong sách.
- Trạng thái: bản thử nghiệm, chờ giáo viên rà soát.
- Tạo lại trang: `python3 cong-cu/tao_trang.py`.

## Công nghệ 12 · Lâm nghiệp – Thuỷ sản (bản thử nghiệm)

- `cong-nghe/`: 27 bài kiến thức nền (Bài 1–27), tóm tắt theo SGK Công nghệ 12 Lâm nghiệp – Thuỷ sản, bộ Kết nối tri thức; mỗi bài có câu tự kiểm tra, câu vận dụng; 10 bài có thêm câu Đúng/Sai ôn chủ đề.
- Dữ liệu nguồn: `cong-cu/cong-nghe-12/bai-NN.json`; dựng lại bằng `python3 cong-cu/tao_trang.py`.
- `cong-nghe-12/`: bản sao ứng dụng luyện đề (9 đề, 252 câu) từ kho `cong-nghe-12`, mốc 68286dd. Kho cũ giữ nguyên.
- Nội dung do trợ lí soạn, chưa được giáo viên duyệt. Số trang ghi theo trang in của sách.
