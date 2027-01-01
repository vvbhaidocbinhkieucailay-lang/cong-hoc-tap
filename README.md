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

## Sinh học 12 (bản thử nghiệm)

- 28 bài lí thuyết sách Kết nối tri thức với cuộc sống, giữ số bài của sách; bỏ 7 bài thực hành (6, 14, 17, 25, 27, 32, 35).
- Mỗi bài: mục tiêu, tóm tắt theo từng phần có ghi trang in, bảng so sánh, hỏi nhanh, điểm dễ nhầm, thuật ngữ, 7 câu luyện tập (6 nhiều lựa chọn, 1 Đúng/Sai). Tổng 196 câu.
- Cách chia học kì là tạm xếp: học kì I gồm Bài 1–18, học kì II gồm Bài 19–34. Chưa có phân phối chương trình lớp 12 của trường; đổi ở trường `hk` trong `cong-cu/sinh12/bai-NN.json`.
- Sách nguồn là bản quét, chữ do máy nhận dạng nên có thể sai sót. Tóm tắt và câu hỏi do trợ lí soạn, chưa được giáo viên duyệt. Lớp 12 không có đề giữa kì, cuối kì tự động.
- Dữ liệu nguồn: `cong-cu/sinh12/bai-NN.json`, `cong-cu/cau-hoi/sinh12-bai-NN.json`.

## Phương án giao diện 2.0 và Học kì I (bản thử nghiệm)

Tất cả nội dung và câu hỏi đang chờ giáo viên duyệt. Bản này được đưa lên tên miền ngày 01/01/2027 theo yêu cầu của giáo viên.

### Chạy thử trên Windows 11

1. Cài Python 3 từ Microsoft Store (miễn phí) nếu máy chưa có.
2. Giải nén, mở thư mục `web`, bấm vào thanh địa chỉ của File Explorer, gõ `cmd` rồi Enter.
3. Gõ `python -m http.server 8000` rồi Enter. Mở trình duyệt tại `http://localhost:8000/`.
4. Thử trên điện thoại cùng Wi-Fi: mở `http://<địa chỉ IP của máy tính>:8000/`. Dừng máy chủ bằng Ctrl + C.

Không mở trực tiếp `index.html` bằng cách bấm đúp: trình duyệt có thể chặn lưu tiến độ.

### Đổi học kì (một nơi duy nhất)

Mở `cong-cu/du-lieu.json`, mục `cau_hinh`:

- `hoc_ki_mac_dinh`: `1` hoặc `2` là học kì hiện khi học sinh chưa chọn.
- `hoc_ki_ghi_de`: chuyển một bài sang kì khác, ví dụ `{"10-15": 2}` (Bài 15 lớp 10 là bài dự phòng, đang đặt ở Học kì II). Đổi thành `1` nếu thầy dạy bài này trong Học kì I.
- `dung_cau_cho_duyet`: `true` cho phép “Thử thách hôm nay” dùng câu đang chờ duyệt, có nhãn thử nghiệm. Đặt `false` khi chỉ muốn dùng câu đã duyệt.
- `phien_ban_cau_hoi`: tăng thêm 1 khi sửa đáp án; kết quả cũ trên máy học sinh của các câu đó sẽ được tính lại từ đầu.

Sau khi sửa, chạy `python cong-cu/tao_trang.py`. Chạy nhiều lần cho cùng kết quả và không xoá nội dung đã có.

### Thêm hoặc sửa một bài

1. Nội dung bài: `cong-cu/sinh10/bai-NN.json` hoặc `cong-cu/sinh11/bai-NN.json` (chép một bài có sẵn làm mẫu; bài thực hành đặt `"loai": "th"`).
2. Câu hỏi của bài: `cong-cu/cau-hoi/sinh10-bai-NN.json`. `cau` là danh sách câu, `nhanh` là mã các câu luyện ngay trong trang bài. Khoá câu nhiều lựa chọn `d` tính từ 0 (0 là phương án đầu).
3. Hình của câu hỏi đặt tại `assets/hinh-cau-hoi/`.
4. Chạy `python cong-cu/tao_trang.py`, mở lại trang để xem.

### Tệp chính

- `assets/style.css`, `assets/cong.js` (đầu trang, tìm kiếm, học kì, lưu tiến độ), `assets/cau.js` (hiển thị và chấm câu), `assets/bai-hoc.js`, `assets/luyen.js` (phòng luyện, ôn câu sai, thử thách).
- `assets/du-lieu/muc-luc.js` (mục lục nhẹ cho trang chủ), `assets/du-lieu/bo/*.js` (mỗi bộ câu một tệp, chỉ tải khi cần).
- `assets/hinh/`: 9 hình minh hoạ cắt từ hai ảnh thiết kế đã duyệt, độ phân giải thấp, nên thay bằng bản gốc nét hơn.

### Lưu tiến độ

Tiến độ và kết quả nằm trong trình duyệt của từng máy (khoá `thayhai.v2`), không gửi đi đâu, không có tên hay lớp của học sinh. Đổi máy hoặc xoá dữ liệu trình duyệt thì mất.

### Khôi phục

Bản đang chạy trên thayhai.io.vn là nhánh `main` của kho `cong-hoc-tap`, mốc `af2a3fa`, chưa bị thay đổi. Muốn bỏ bản 2.0: không dùng thư mục này. Nếu sau này đã đưa lên và cần quay lại: `git revert <mã commit>` rồi đẩy thường, không ép đẩy.
