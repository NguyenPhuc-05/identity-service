# Identity Service

Dịch vụ định danh dùng chung cho các ứng dụng được đăng ký. FastAPI quản lý đăng ký, đăng nhập, hồ sơ và quyền chủ sở hữu. Khi ứng dụng gửi `client_id` đã đăng ký, dịch vụ cấp JWT với `aud` tương ứng. Cùng một tài khoản có thể đăng nhập từ hai ứng dụng khác nhau.

| Endpoint | Mục đích |
|---|---|
| `GET /health` | Trạng thái dịch vụ |
| `POST /register` | Đăng ký tài khoản |
| `POST /login` | Nhận JWT theo `client_id` |
| `GET /me` | Xem thông tin tài khoản trong phiên |
| `GET /admin/users` | Danh sách tài khoản cho chủ sở hữu |

## Chạy cục bộ trên Windows

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Điền khóa JWT thử tối thiểu 32 ký tự và danh sách client cần dùng. Có thể tạo khóa bằng `python -c "import secrets; print(secrets.token_urlsafe(48))"`. Sau đó chạy:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --env-file .env --host 127.0.0.1 --port 8001
```

Chạy `python -m pytest -q` với môi trường ảo đang kích hoạt. CI có bước kiểm tra thêm trên PostgreSQL.

## Triển khai riêng trên Render

1. Tạo PostgreSQL cho định danh và cấu hình URL qua `IDP_DATABASE_URL` của Web Service. Trên Render dịch vụ mặc định yêu cầu PostgreSQL. Bản demo có thể đặt `ALLOW_EPHEMERAL_SQLITE=true` để dùng SQLite tạm; tài khoản thử có thể mất khi dịch vụ ngủ hoặc triển khai lại.
2. Đặt `CLIENT_IDS` thành danh sách client hợp lệ và `FRONTEND_ORIGINS` thành danh sách origin của frontend được phép gọi. Ví dụ Iris dùng `iris-svm-api`.
3. Đặt khóa ký và thông tin chủ sở hữu trong biến môi trường. Với hợp đồng HS256 hiện tại, chỉ chia sẻ khóa ký với backend ứng dụng tin cậy. Mỗi backend xác thực `aud` của chính ứng dụng.
4. Khởi chạy `identity-service-v2` từ `render.yaml` và thử `/health`, `/register`, `/login` trước khi trỏ frontend tới URL mới.
