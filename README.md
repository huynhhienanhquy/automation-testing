# Toolshop Automation Testing

[![Trạng thái GitHub Actions](https://github.com/huynhhienanhquy/automation-testing/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/huynhhienanhquy/automation-testing/actions/workflows/ci.yml)

Bộ kiểm thử cuối kỳ cho Toolshop bằng Python 3.12, Playwright và Pytest. Chạy cùng một suite trên PROD và BUGGY để đối chiếu hành vi qua UI, REST API, mocking và BDD. GitHub Actions cấu hình ba trình duyệt trên Toolshop Docker và một job riêng cho BUGGY công khai.

## Cài đặt

Cần Python 3.12, Git và mạng tới môi trường được chọn. Cần Docker Compose v2 để chạy Toolshop cục bộ.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install
Copy-Item .env.example .env
```

**Linux và macOS**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install
cp .env.example .env
```

Trên Ubuntu dùng `python -m playwright install --with-deps` để cài thư viện hệ thống. Các lệnh bên dưới dùng Python của môi trường ảo. Trong PowerShell có thể dùng trực tiếp `.\.venv\Scripts\python.exe` thay cho `python`.

## Cấu hình môi trường

Có thể sửa `.env` theo bảng sau. Biến của shell ưu tiên hơn `.env`.

| Môi trường | BASE_URL | API_URL | ROUTE_PREFIX |
|---|---|---|---|
| PROD công khai | https://practicesoftwaretesting.com | https://api.practicesoftwaretesting.com | rỗng |
| BUGGY công khai | https://with-bugs.practicesoftwaretesting.com | https://api-with-bugs.practicesoftwaretesting.com | /# |
| Docker | http://localhost:4200 | http://localhost:8091 | rỗng |

Ví dụ chuyển sang BUGGY trong một phiên PowerShell hoặc shell POSIX.

```powershell
$env:BASE_URL = 'https://with-bugs.practicesoftwaretesting.com'
$env:API_URL = 'https://api-with-bugs.practicesoftwaretesting.com'
$env:ROUTE_PREFIX = '/#'
python -m pytest
```

```bash
BASE_URL=https://with-bugs.practicesoftwaretesting.com \
API_URL=https://api-with-bugs.practicesoftwaretesting.com \
ROUTE_PREFIX='/#' python -m pytest
```

Chạy PROD bằng cấu hình mặc định trong `.env.example` và cùng lệnh `python -m pytest`. Khi muốn trở về `.env` trong PowerShell, xóa giá trị đã export bằng `Remove-Item Env:BASE_URL, Env:API_URL, Env:ROUTE_PREFIX`.

## Chạy test

### Xuất báo cáo trên Windows

Sau khi cài đặt, mở PowerShell tại thư mục repo và chạy PROD bằng Python trong `.venv`.

```powershell
$python = '.\.venv\Scripts\python.exe'

$env:BASE_URL = 'https://practicesoftwaretesting.com'
$env:API_URL = 'https://api.practicesoftwaretesting.com'
$env:ROUTE_PREFIX = ''

& $python -m pytest --browser chromium -n 2 --html=test-results/prod.html --self-contained-html --tracing=retain-on-failure --screenshot=only-on-failure --output=test-results/prod-browser
if (Test-Path -LiteralPath '.\test-results\prod.html') {
    Invoke-Item .\test-results\prod.html
}
```

Để chạy riêng một nhóm, dùng một trong các lệnh sau trong cùng cửa sổ PowerShell. Để đổi trình duyệt, thêm `--browser firefox` hoặc `--browser webkit` vào lệnh chạy.

```powershell
& $python -m pytest -m smoke
& $python -m pytest -m api
& $python -m pytest -m bdd
```

Để chạy BUGGY, giữ nguyên cửa sổ PowerShell và đổi các biến môi trường. Một số test sẽ thất bại vì hành vi đã ghi trong [báo cáo lỗi BUGGY](docs/BUG_REPORT.md). Để trở về PROD, dán lại khối lệnh PROD ở trên.

```powershell
$env:BASE_URL = 'https://with-bugs.practicesoftwaretesting.com'
$env:API_URL = 'https://api-with-bugs.practicesoftwaretesting.com'
$env:ROUTE_PREFIX = '/#'

& $python -m pytest --browser chromium -n 2 --html=test-results/buggy.html --self-contained-html --tracing=retain-on-failure --screenshot=only-on-failure --output=test-results/buggy-browser
if (Test-Path -LiteralPath '.\test-results\buggy.html') {
    Invoke-Item .\test-results\buggy.html
}
```

### Lệnh chung

| Nhóm | Lệnh |
|---|---|
| Thu thập | `python -m pytest --collect-only -q` |
| Toàn bộ | `python -m pytest` |
| Smoke | `python -m pytest -m smoke` |
| Regression | `python -m pytest -m regression` |
| API | `python -m pytest -m api` |
| UI | `python -m pytest tests/ui` |
| BDD | `python -m pytest tests/bdd` |
| Mocking | `python -m pytest -m mocking` |
| Ma trận local | `python -m pytest --browser chromium` · `python -m pytest --browser firefox` · `python -m pytest --browser webkit` |
| Chạy song song | `python -m pytest -n 2` hoặc dùng `-n auto` theo tài nguyên máy |
| Xem trực tiếp | `python -m pytest --headed` |

`python -m pytest --browser chromium -n 2 --html=test-results/report.html --self-contained-html --tracing=retain-on-failure --screenshot=only-on-failure --output=test-results/browser --durations=10`

Mở báo cáo HTML trực tiếp bằng trình duyệt. Pytest-playwright dọn thư mục `--output` trước mỗi lượt, nên đặt báo cáo HTML ngoài thư mục đó. Dùng `python -m playwright show-trace <đường-dẫn-trace.zip>` để xem các thao tác, DOM và request mạng. Trace từ phiên đăng nhập trên Toolshop công khai chứa dữ liệu xác thực và được giữ cục bộ.

![Trace Viewer của ca sắp xếp tên trên BUGGY](docs/screenshots/trace-viewer.png)

## Docker và GitHub Actions

Có thể chạy Toolshop trong Bash, Git Bash hoặc WSL có Docker. Compose dùng image API và UI của Toolshop cùng Nginx hỗ trợ x64 và ARM64. Chọn cấu hình Docker trong bảng môi trường và tạo hai mật khẩu tạm cho cơ sở dữ liệu chạy test.

```bash
export BASE_URL=http://localhost:4200 API_URL=http://localhost:8091 ROUTE_PREFIX=''
export TOOLSHOP_DB_ROOT_PASSWORD="$(openssl rand -hex 20)"
export TOOLSHOP_DB_PASSWORD="$(openssl rand -hex 20)"
bash toolshop/ci-start.sh
python -m pytest --browser chromium -n 2
docker compose --project-name toolshop-qa --file toolshop/compose.yml down
```

Lệnh khởi động chạy migration và seed cho dự án Compose `toolshop-qa`. Dùng một database thử nghiệm mới cho mỗi lần chạy CI. Nếu giữ volume cục bộ giữa các lần chạy, tiếp tục dùng cùng biến mật khẩu hoặc tạo project sạch.

Workflow chạy khi push vào `main`, mở hoặc cập nhật pull request và chọn **Run workflow**. Ba job PROD khởi động Toolshop riêng cho Chromium, Firefox và WebKit. Job BUGGY dùng image `sprint5-with-bugs` chính thức và chạy cùng suite với `continue-on-error`. Để kiểm tra site BUGGY công khai từ GitHub Actions, chọn **Run workflow** và bật `buggy_public`. [Workflow](.github/workflows/ci.yml) · [GitHub Actions](https://github.com/huynhhienanhquy/automation-testing/actions).

Job BUGGY báo đạt khi bộ test có ca chạy đạt, không gặp lỗi setup và tái hiện được lỗi sắp xếp hoặc lỗi chủ đề Contact đã ghi nhận. Báo cáo HTML vẫn ghi các ca thất bại và trang tổng kết Actions hiển thị số ca theo từng kết quả. [Báo cáo lỗi BUGGY](docs/BUG_REPORT.md).

Mục **Artifacts** của mỗi lượt giữ báo cáo HTML trong 7 ngày. Khi test lỗi, job PROD lưu trace và screenshot từ môi trường Docker. Job BUGGY lưu screenshot của các ca lỗi và trace từ các ca duyệt công khai.

[![GitHub Actions báo Success, ba job PROD đạt và có bốn artifact](docs/screenshots/ci-success.png)](https://github.com/huynhhienanhquy/automation-testing/actions/runs/46817406285)

## Kiến trúc

- `config/` nạp cấu hình, tạo route web và chọn hợp đồng đăng ký theo phiên bản.
- `pages/` và `components/` chứa locator và hành động. Assertion nằm ở test hoặc step kiểm chứng.
- `api/` dùng Playwright APIRequestContext cho API nghiệp vụ và tạo tài khoản riêng.
- `conftest.py` khai báo fixture session cho API và storage state. Fixture function tạo context mới và dữ liệu riêng cho test ghi.
- `tests/` chứa nhóm UI, API, mocking và BDD. `data/` chứa dữ liệu tìm kiếm.
- `docs/` lưu đối chiếu yêu cầu, bằng chứng và giải thích vấn đáp. [Kiến trúc](docs/ARCHITECTURE.md) · [Ma trận yêu cầu](docs/REQUIREMENTS_CHECKLIST.md) · [Báo cáo BUGGY](docs/BUG_REPORT.md) · [Báo cáo cuối](docs/FINAL_REPORT.md).

## Bảng test case

| ID | Chức năng | Mô tả | Các bước | Input | Kết quả mong đợi | Mã test |
|---|---|---|---|---|---|---|
| UI-01 | Danh mục | Hiển thị sản phẩm và giá | Mở trang chủ và đọc toàn bộ thẻ hiện tại | Danh mục động | Tên và giá khớp dữ liệu phản hồi | [test](tests/ui/test_catalog.py) |
| UI-02 | Tìm kiếm | Kết quả hợp lệ hoặc trạng thái rỗng | Nhập từ khóa và bấm Search | pliers, hammer, từ khóa không tồn tại | Mọi tên khớp từ khóa hoặc có thông báo rỗng | [test](tests/ui/test_catalog.py) |
| UI-03 | Tìm kiếm | Reset tìm kiếm | Bấm nút reset cạnh ô tìm | pliers | Ô nhập trống, tên sản phẩm ban đầu trở lại | [test](tests/ui/test_catalog.py) |
| UI-04 | Sắp xếp | Đúng thứ tự theo lựa chọn | Chọn từng tùy chọn và đọc tất cả giá/tên trang hiện tại | A–Z, Z–A, giá tăng, giá giảm | Thứ tự đúng chiều hiển thị | [test](tests/ui/test_catalog.py) |
| UI-05 | Bộ lọc | Lọc theo danh mục/thương hiệu | Chọn checkbox lấy từ dữ liệu sản phẩm hiện tại | Danh mục và thương hiệu động | Tất cả kết quả thuộc nhóm đã chọn | [test](tests/ui/test_catalog.py) |
| UI-06 | Bộ lọc | Kết hợp danh mục và thương hiệu | Chọn danh mục, rồi chọn thương hiệu tương ứng | Cặp danh mục/thương hiệu động | Mọi kết quả thuộc giao của hai nhóm | [test](tests/ui/test_catalog.py) |
| UI-07 | Bộ lọc | Thanh trượt giá | Focus núm trên, bấm PageDown, đọc giá | Giới hạn trên mới lấy từ slider | Núm dịch chuyển và mọi giá ≤ giới hạn | [test](tests/ui/test_catalog.py) |
| UI-08 | Chi tiết | Thông tin nhất quán với thẻ | Chọn sản phẩm, đọc tên, giá và mô tả | Sản phẩm còn hàng đầu tiên | Tên và giá khớp, mô tả đủ nội dung | [test](tests/ui/test_catalog.py) |
| UI-09 | Chi tiết | Tăng và giảm số lượng | Bấm nút tăng rồi giảm | 1 → 2 → 1 | Số lượng hiện đúng sau từng bước | [test](tests/ui/test_catalog.py) |
| UI-10 | Điều hướng | Home từ Contact | Bấm Home trên thanh điều hướng | Đường dẫn cấu hình | Đến trang chủ và thấy danh mục | [test](tests/ui/test_catalog.py) |
| UI-11 | Tab mới | GitHub từ footer | Bấm GitHub, bắt sự kiện popup và đọc URL | Link GitHub của Toolshop | Tab mới điều hướng đến repo Toolshop | [test](tests/ui/test_catalog.py) |
| UI-12 | Giỏ hàng | Kiểm tra giá và thành tiền một dòng | Thêm một sản phẩm rồi mở giỏ | 1 sản phẩm động | Đúng sản phẩm, SL, đơn giá, thành tiền và tổng | [test](tests/ui/test_cart.py) |
| UI-13 | Giỏ hàng | Tổng của nhiều sản phẩm | Thêm hai sản phẩm khác nhau rồi mở giỏ | 2 sản phẩm, SL 2 và 1 | Hai dòng và tổng đúng theo Decimal | [test](tests/ui/test_cart.py) |
| UI-14 | Giỏ hàng | Thay đổi số lượng | Sửa số lượng và rời ô nhập | SL mới 3 | Thành tiền dòng và tổng bằng 3 × đơn giá | [test](tests/ui/test_cart.py) |
| UI-15 | Giỏ hàng | Xóa mặt hàng cuối | Bấm nút xóa đúng dòng | Mặt hàng vừa thêm | Giỏ rỗng và có thông báo | [test](tests/ui/test_cart.py) |
| UI-16 | Xác thực | Kiểm tra hai trường bắt buộc | Bấm Login khi cả hai trường trống | Trống | Lỗi bắt buộc cho email và password | [test](tests/ui/test_accounts.py) |
| UI-17 | Xác thực | Từ chối đăng nhập sai | Nhập email/mật khẩu sinh mới rồi bấm Login | Email UUID | Hiện lỗi và giữ trang login | [test](tests/ui/test_accounts.py) |
| UI-18 | Xác thực | Đăng nhập hợp lệ | Nhập thông tin và đăng nhập | Tài khoản riêng | Đến Account và menu hiển thị tên khách | [test](tests/ui/test_accounts.py) |
| UI-19 | Xác thực | Đăng xuất | Mở menu và chọn Sign out | Phiên thử nghiệm hiện tại | Link Sign in hiển thị cho khách | [test](tests/ui/test_accounts.py) |
| UI-20 | Xác thực | Đăng ký qua giao diện | Điền form hợp lệ rồi bấm Register | Customer và địa chỉ thử nghiệm | Chuyển sang trang đăng nhập | [test](tests/ui/test_accounts.py) |
| UI-21 | Hồ sơ | Đọc dữ liệu từ phiên đã lưu | Mở Account/Profile ở context mới | Tên/email đã đăng ký | Tên họ và email khớp tài khoản | [test](tests/ui/test_accounts.py) |
| UI-22 | Hồ sơ | Cập nhật tên riêng | Đổi tên, lưu và mở lại | Morgan | Tên hiển thị sau khi mở lại | [test](tests/ui/test_accounts.py) |
| UI-23 | Tài khoản | Tái sử dụng phiên cho trang Account | Đi thẳng tới Account ở context khác | Tên tài khoản trong fixture | Ở trang Account và hiện tên khách | [test](tests/ui/test_accounts.py) |
| UI-24 | Contact | Validation thông điệp và chủ đề | Gửi form rỗng | Trống | Hiện cả hai lỗi bắt buộc | [test](tests/ui/test_contact.py) |
| UI-25 | Contact | Danh sách chủ đề hợp lệ | Đọc các tùy chọn có thể chọn | Chủ đề hỗ trợ | Các lựa chọn là chủ đề nghiệp vụ | [test](tests/ui/test_contact.py) |
| UI-26 | Contact | Gửi tệp rỗng | Điền form, chọn tệp, gửi và kiểm tra upload | empty.txt | Upload thành công và UI hiện xác nhận | [test](tests/ui/test_contact.py) |
| API-01 | Status | Kiểm tra trạng thái dịch vụ | GET /status | Không | 200, app Toolshop và version hợp lệ | [test](tests/api/test_toolshop_api.py) |
| API-02 | Danh mục API | Kiểm tra cấu trúc JSON | GET /products và kiểm tra kiểu từng trường | Danh mục động | 200, pagination và dữ liệu có kiểu đúng | [test](tests/api/test_toolshop_api.py) |
| API-03 | Chi tiết API | Đọc một sản phẩm tồn tại | Lấy ID động, GET chi tiết và so sánh | ID được trả về từ danh mục | ID, tên và giá khớp với danh sách | [test](tests/api/test_toolshop_api.py) |
| API-04 | Chi tiết API | Tra cứu sản phẩm không tồn tại | GET chi tiết theo ID đã sinh | UUID | 404 và thông điệp not found | [test](tests/api/test_toolshop_api.py) |
| API-05 | Tìm kiếm API | Trả về kết quả phù hợp | GET /products/search | q=pliers | 200 và mọi tên sản phẩm khớp | [test](tests/api/test_toolshop_api.py) |
| API-06 | Đăng ký API | Tạo khách hàng | POST /users/register và kiểm tra định danh | Customer tự sinh | 201, ID và thông tin nhận diện chính xác | [test](tests/api/test_toolshop_api.py) |
| API-07 | Xác thực API | Dùng bearer token đọc hồ sơ | POST login rồi GET /users/me | Token từ đăng nhập hợp lệ | 200, hồ sơ thuộc người đăng nhập | [test](tests/api/test_toolshop_api.py) |
| API-08 | Xác thực API | Từ chối email không tồn tại | POST /users/login | Email ngẫu nhiên | 401 và không phát token | [test](tests/api/test_toolshop_api.py) |
| API-09 | Hồ sơ API | Yêu cầu xác thực | GET /users/me | Không | 401 và không trả hồ sơ | [test](tests/api/test_toolshop_api.py) |
| MOCK-01 | Chặn ảnh | Danh mục vẫn tìm kiếm được | Chặn ảnh, bắt requestfailed, tìm sản phẩm | pliers | Có request bị chặn và vẫn hiện kết quả | [test](tests/mocking/test_catalog_mocking.py) |
| MOCK-02 | Giả lập | API tìm kiếm trả kết quả rỗng | Mở danh mục, giả lập phản hồi tìm kiếm rỗng rồi tìm pliers | JSON data rỗng | Route được gọi, hiện thông báo và 0 thẻ | [test](tests/mocking/test_catalog_mocking.py) |
| BDD-01 | Đặt hàng | Search → Chi tiết → Giỏ → Thanh toán | Tìm sản phẩm, chọn SL, điền địa chỉ, xác nhận COD | pliers × 1, hammer × 2 | Xác nhận đơn và có số invoice | [test](tests/bdd/step_defs/test_purchase_steps.py) |

Bảng có tiền điều kiện và marker đầy đủ nằm trong [TEST_CASES.md](docs/TEST_CASES.md).

## Thành viên và sử dụng AI

| Thành viên | Phân công cần được nhóm xác nhận |
|---|---|
| Thành viên 1 · bổ sung họ tên/MSSV | POM, kiểm thử UI và khảo sát DOM |
| Thành viên 2 · bổ sung họ tên/MSSV | API, fixture, dữ liệu và BDD |
| Thành viên 3 · tùy số lượng thành viên | CI/Docker, kiểm tra BUGGY và bằng chứng |

Codex hỗ trợ đọc đề, khảo sát chức năng, viết và chỉnh sửa mã, chạy test, phân tích báo cáo, xây dựng cấu hình CI và tài liệu. Các thành viên cần xác nhận phân công và có commit của chính mình. Phần kiến trúc có câu hỏi vấn đáp dựa trên mã hiện tại.

## Xử lý sự cố

- Kiểm tra `${API_URL}/status` và các URL trong `.env` khi API hoặc trang chủ không truy cập được. Kiểm tra `ROUTE_PREFIX=/#` khi chạy BUGGY.
- Nếu Playwright báo thiếu browser, chạy lệnh install bằng cùng Python dùng để gọi pytest. Nếu browser chạy trên bản Chromium riêng, `PLAYWRIGHT_EXECUTABLE_PATH` cho phép truyền đường dẫn executable.
- Để phân tích lỗi bất thường, chạy lại test theo node ID với một worker, giữ trace và đối chiếu trạng thái mạng. Báo cáo cuối ghi các bằng chứng đã quan sát.
- Tài khoản và đơn thử nghiệm sinh riêng cho mỗi test ghi. Fixture dọn tài nguyên Playwright và file storage; API khách hàng không có quy trình cleanup đầy đủ đã xác minh dành cho dữ liệu server công khai.
