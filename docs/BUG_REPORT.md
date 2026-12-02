# Báo cáo lỗi Toolshop BUGGY

Lượt cuối ghi **25 đạt và 20 thất bại**. Trong 20 thất bại, 15 instance đối chiếu được với 9 lỗi nghiệp vụ. Năm instance còn lại đang chờ xác minh. Mỗi lỗi dưới đây được đối chiếu trên Chromium với cùng test và kỳ vọng nghiệp vụ cho cả PROD và BUGGY. `test-results/` giữ các trace thô cục bộ. Các ảnh đã chọn nằm trong `docs/screenshots/`.

| Mã | Hành vi sai trên BUGGY | Mức độ | Test | Bằng chứng |
|---|---|---|---|---|
| BUG-001 | Đảo chiều sắp xếp tên và giá | Trung bình | UI-04 | [Ảnh kết quả](screenshots/BUG-001.png), [Trace Viewer](screenshots/trace-viewer.png) |
| BUG-002 | Home từ Contact vẫn mở Contact | Trung bình | UI-10 | [Ảnh tại Contact](screenshots/BUG-002.png) |
| BUG-003 | Login trống gửi request và bỏ qua lỗi bắt buộc tại từng trường | Trung bình | UI-16 | [Ảnh form](screenshots/BUG-003.png) |
| BUG-004 | Danh sách chủ đề Contact chứa các mục hiển thị lỗi | Trung bình | UI-25 | [Ảnh form](screenshots/BUG-004.png), [Trace assertion](screenshots/BUG-004-trace.png) |
| BUG-005 | Menu tài khoản báo không tìm thấy dữ liệu sau khi đăng nhập | Trung bình | UI-18, UI-23 | [Ảnh menu](screenshots/BUG-005.png) |
| BUG-006 | Profile điền họ vào trường tên | Trung bình | UI-21 | [Ảnh form Profile](screenshots/BUG-006.png) |
| BUG-007 | Thành tiền dòng bằng 0 dù đơn giá và số lượng khác 0 | Cao | UI-12, UI-14 | [Ảnh giỏ hàng](screenshots/BUG-007.png) |
| BUG-008 | Nút tăng số lượng giữ giá trị 1 | Cao | UI-09, UI-13 | [Ảnh trang sản phẩm](screenshots/BUG-008.png) |
| BUG-009 | Nút xóa không bỏ mặt hàng cuối khỏi giỏ | Cao | UI-15 | [Ảnh giỏ sau khi bấm xóa](screenshots/BUG-009.png) |

## BUG-001 · Các lựa chọn tên và giá áp dụng chiều ngược

- **Môi trường và tiền điều kiện** · BUGGY, trang chủ có nhiều sản phẩm với tên và giá khác nhau.
- **Tái hiện** · Chọn lần lượt Name (A - Z), Name (Z - A), Price (Low - High) và Price (High - Low).
- **Mong đợi** · Mỗi lựa chọn áp dụng chiều ghi trên nhãn.
- **Thực tế** · Cả bốn biến thể thất bại. Ví dụ Name (A - Z) gửi `sort=name,desc` và UI hiển thị theo thứ tự giảm; Price (Low - High) gửi `sort=price,desc`.
- **Đối chiếu** · UI-04 đạt cả bốn biến thể trên PROD; bốn biến thể BUGGY tính chung một lỗi. Trace xác nhận giá trị request; chưa kết luận phần triển khai nội bộ.

## BUG-002 · Nút Home không rời trang Contact

- **Môi trường và tiền điều kiện** · BUGGY, đang mở Contact.
- **Tái hiện** · Bấm Home ở header.
- **Mong đợi** · Trình duyệt chuyển sang route trang chủ và hiển thị danh mục.
- **Thực tế** · Trình duyệt giữ route `/#/contact`. DOM quan sát được gắn `href="#/contact"` cho link Home.
- **Đối chiếu** · UI-10 đạt trên PROD và lỗi trên BUGGY.

## BUG-003 · Bỏ qua validation cục bộ khi bỏ trống đăng nhập

- **Môi trường và tiền điều kiện** · BUGGY, mở trang login như khách chưa xác thực.
- **Tái hiện** · Giữ email và mật khẩu trống rồi bấm Login.
- **Mong đợi** · Hiện thông điệp bắt buộc cho cả hai trường.
- **Thực tế** · Không xuất hiện lỗi cạnh hai trường; trình duyệt gửi POST `/users/login` và API trả 401.
- **Đối chiếu** · UI-16 đạt trên PROD và lỗi trên BUGGY. Không sử dụng tài khoản chung trong ca này.

## BUG-004 · Chủ đề Contact chứa hai mục báo lỗi

- **Môi trường và tiền điều kiện** · BUGGY, mở Contact.
- **Tái hiện** · Mở danh sách Subject và đọc các mục có thể chọn.
- **Mong đợi** · Sáu chủ đề hỗ trợ nghiệp vụ.
- **Thực tế** · Có thêm `Error 101: Subject not found` và `Error 202: Translation error` trong các lựa chọn. Assertion trong trace ghi danh sách thực tế và danh sách mong đợi.
- **Đối chiếu** · UI-25 đạt trên PROD và lỗi trên BUGGY.

## BUG-005 · Menu tài khoản hiển thị User Data not found

- **Môi trường và tiền điều kiện** · BUGGY, tài khoản riêng được tạo qua API.
- **Tái hiện** · Đăng nhập hợp lệ, mở trang Account và đọc nhãn menu. Tái hiện lần hai khi mở Account trong context mới được phục hồi phiên.
- **Mong đợi** · Menu hiển thị tên khách đã đăng ký.
- **Thực tế** · API đọc `/users/me` trả 200 nhưng menu hiển thị `User Data not found`.
- **Đối chiếu** · UI-18 và UI-23 đạt trên PROD, lỗi trên BUGGY. Hai ca tính chung lỗi menu.

## BUG-006 · Tên và họ hiển thị sai trường Profile

- **Môi trường và tiền điều kiện** · BUGGY, đăng ký tài khoản riêng với tên Taylor và họ Tester rồi đăng nhập.
- **Tái hiện** · Mở Account → Profile trong context nhận storage state.
- **Mong đợi** · Ô First name là Taylor, ô Last name là Tester, email khớp tài khoản.
- **Thực tế** · Email khớp và request hồ sơ trả 200, nhưng ô First name hiển thị Tester. Ảnh Profile cho thấy giá trị hai trường.
- **Đối chiếu** · UI-21 đạt trên PROD, lỗi trên BUGGY. Lỗi này quan sát được trong form Profile, khác với lỗi nhãn menu BUG-005.

## BUG-007 · Giỏ có đơn giá nhưng thành tiền dòng bằng 0

- **Môi trường và tiền điều kiện** · BUGGY, tài khoản thử nghiệm riêng, sản phẩm còn bán.
- **Tái hiện** · Thêm một sản phẩm, mở giỏ và đọc cột Price, Quantity và Total.
- **Mong đợi** · Thành tiền mỗi dòng bằng đơn giá × số lượng.
- **Thực tế** · Với Combination Pliers, giỏ ghi đơn giá $14.15, số lượng 1 và thành tiền dòng $00.00. Ca tăng số lượng cũng quan sát thành tiền dòng vẫn bằng 0.
- **Đối chiếu** · UI-12 và UI-14 đạt trên PROD và lỗi trên BUGGY. Gộp hai ca vào cùng lỗi tính/hiển thị thành tiền.

## BUG-008 · Nút tăng số lượng không đổi giá trị

- **Môi trường và tiền điều kiện** · BUGGY, mở chi tiết sản phẩm còn hàng.
- **Tái hiện** · Xác nhận số lượng mặc định là 1, bấm nút tăng một lần.
- **Mong đợi** · Ô số lượng chuyển sang 2 trước khi thêm giỏ.
- **Thực tế** · Sau khi bấm nút tăng, giá trị vẫn là 1. Ca thêm hai sản phẩm cũng ghi 1 cho dòng dự kiến có 2 đơn vị.
- **Đối chiếu** · UI-09 và UI-13 đạt trên PROD. BUGGY lỗi trên cả hai và màn hình chi tiết đã tái hiện ở nhiều lượt. Tính chung một lỗi thao tác số lượng.

## BUG-009 · Xóa mặt hàng cuối không làm rỗng giỏ

- **Môi trường và tiền điều kiện** · BUGGY, tài khoản riêng có một mặt hàng trong giỏ.
- **Tái hiện** · Mở giỏ và bấm nút X màu đỏ trên dòng hàng.
- **Mong đợi** · Mặt hàng bị xóa và UI thông báo giỏ trống.
- **Thực tế** · Dòng hàng vẫn hiển thị, số dòng còn 1. Trace có thao tác click và assertion chờ giỏ trống.
- **Đối chiếu** · UI-15 đạt trên PROD và tái hiện lỗi trên hai lượt BUGGY. Hành vi xóa độc lập với hiển thị thành tiền và tăng số lượng.

## Phân loại năm thất bại chưa tính là lỗi

| Ca | Quan sát ở lượt BUGGY cuối | Phân loại |
|---|---|---|
| BDD-01 · pliers × 1 | Confirm COD vẫn bị khóa. Cần đối chiếu các điều kiện riêng của bước payment BUGGY. | UNCONFIRMED |
| BDD-01 · hammer × 2 | Trường billing address có giá trị lặp `12 Test Lane12 Test Lane`. Chưa đủ lần lặp để loại trừ vấn đề thời điểm render form. | UNCONFIRMED |
| UI-20 | Submit đăng ký hợp lệ vẫn ở route Register. Cần xác định validation nào chặn luồng. | UNCONFIRMED |
| UI-22 | Đổi tên và bấm lưu, không quan sát thấy PUT/PATCH tương ứng. Cần đối chiếu dữ liệu địa chỉ và ràng buộc form. | UNCONFIRMED |
| UI-26 | Không thấy POST attach-file sau khi gửi form. Cần phân biệt validation subject và quy trình upload. | UNCONFIRMED |

## Khác biệt hợp lệ và quy tắc phân loại

| Phân loại | Quy tắc hoặc ví dụ |
|---|---|
| `PRODUCT_BUG` | Cùng test xanh PROD, đỏ BUGGY, tái hiện được và có ảnh hoặc trace. |
| `ENVIRONMENT_DIFFERENCE` | Hash route, danh mục và kiểu ID, cấu trúc địa chỉ, cơ chế lưu phiên, BUGGY không có `/carts`. Giỏ được thao tác qua UI ở cả hai nơi. |
| `INFRASTRUCTURE_FAILURE` | Lỗi truy cập hoặc HTTP 5xx, có log/trace. Các lượt PROD quan sát được 500 khi đăng ký và lỗi do sản phẩm công khai đổi dữ liệu giữa hai request. |
| `TEST_IMPLEMENTATION_ERROR` | Locator giả định một phiên bản, ví dụ bắt toast thêm giỏ, selector rộng gây strict-mode hoặc chọn thẻ mà không kiểm tra tồn kho ở chi tiết. Những ca này đã sửa và chạy lại. |
| `FLAKY_TEST` | Kết quả thay đổi khi chạy lại cùng mã. Một lần pass sau rerun vẫn được ghi nhận để phân tích. |
| `UNCONFIRMED` | Thiếu bằng chứng xác định hành vi hoặc chưa phân biệt được nguyên nhân. Các ca timeout chưa đủ điều kiện không được tính điểm. |

Bằng chứng chứa phiên đăng nhập được giữ cục bộ. Khi đối chiếu kết quả báo lỗi, chọn screenshot đã kiểm tra hoặc mở trace cục bộ trong Playwright.
