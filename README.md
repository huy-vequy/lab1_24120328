# Financial Sentiment Analysis API

## Thông tin sinh viên
* **Họ và tên:** Vũ Quốc Huy
* **MSSV:** 24120328
* **Môn học:** Tư Duy Tính Toán

## Mô tả hệ thống
Hệ thống này là một Web API được xây dựng bằng FastAPI, có chức năng phân tích cảm xúc của các đoạn tin tức hoặc sự kiện tài chính. Dựa trên nội dung đầu vào, mô hình học máy sẽ phân loại tin tức đó mang ý nghĩa **Tích cực (POSITIVE)**, **Tiêu cực (NEGATIVE)**, hoặc **Trung lập (NEUTRAL)** đối với thị trường tài chính, kèm theo độ tự tin của dự đoán.

* **Tên mô hình:** `ProsusAI/finbert`
* **Liên kết mô hình:** [https://huggingface.co/ProsusAI/finbert](https://huggingface.co/ProsusAI/finbert)

## Cấu trúc thư mục
* `main.py`: Chứa toàn bộ logic ứng dụng, bao gồm lớp `FinancialSentimentModel` để quản lý mô hình AI và các endpoint của FastAPI.
* `test_api.py`: Script Python dùng để kiểm thử tự động các endpoint của API.
* `requirements.txt`: Danh sách các thư viện cần thiết để chạy hệ thống.
* `README.md`: Tài liệu hướng dẫn sử dụng dự án.

## Hướng dẫn cài đặt
1. Mở Terminal tại thư mục chứa mã nguồn.
2. Cài đặt các thư viện yêu cầu bằng lệnh:
    python -m pip install -r requirements.txt

## Hướng dẫn chạy chương trình
Khởi động API Server bằng lệnh:
   python -m uvicorn main:app --reload

Chờ đến khi Terminal hiển thị dòng `INFO: Application startup complete.`, server sẽ chạy tại địa chỉ `http://127.0.0.1:8000`.

## Hướng dẫn kiểm thử và gọi API

### Phương pháp 1: Sử dụng kịch bản kiểm thử tự động
1. Mở một Terminal mới (vẫn giữ nguyên Terminal đang chạy server).
2. Chạy lệnh sau:
    python test_api.py

3. Kịch bản sẽ tự động gọi endpoint `/health` để kiểm tra trạng thái và endpoint `/predict` với các mẫu tin tức thực tế, sau đó in kết quả rõ ràng ra màn hình.

### Phương pháp 2: Sử dụng giao diện Swagger UI
FastAPI cung cấp giao di ện web tương tác để kiểm thử API trực tiếp trên trình duyệt.
1. Truy cập vào địa chỉ: `http://127.0.0.1:8000/docs`
2. Mở rộng mục **POST `/predict`** và bấm nút **Try it out**.
3. Tại ô **Request body**, nhập dữ liệu JSON cần phân tích. Ví dụ:

    {
      "text": "The5ers just increased their maximum drawdown limit for funded accounts."
    }

4. Bấm nút **Execute** màu xanh và xem kết quả JSON trả về ở mục **Server response**.

## Video Demo
https://drive.google.com/file/d/1l8aQ7Rk8wWBkSw-S9gI8-F3sbSStBRQT/view?usp=sharing