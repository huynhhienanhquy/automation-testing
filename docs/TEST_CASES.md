# Danh mục test case

Các dòng có tham số tạo nhiều test instance. Các test đều thuộc regression.

| ID | Chức năng | Mô tả | Tiền điều kiện | Các bước | Dữ liệu | Kết quả mong đợi | Mã test | Marker |
|---|---|---|---|---|---|---|---|---|
| UI-01 | Danh mục | Hiển thị sản phẩm và giá | Có dữ liệu seed | Mở trang chủ và đọc toàn bộ thẻ hiện tại | Danh mục động | Tên và giá khớp dữ liệu phản hồi | [test](../tests/ui/test_catalog.py) | smoke, regression |
| UI-02 | Tìm kiếm | Kết quả hợp lệ hoặc trạng thái rỗng | Trang chủ đã tải | Nhập từ khóa và bấm Search | pliers, hammer, từ khóa không tồn tại | Mọi tên khớp từ khóa hoặc có thông báo rỗng | [test](../tests/ui/test_catalog.py) | ui, regression |
| UI-03 | Tìm kiếm | Reset tìm kiếm | Đã kích hoạt tìm kiếm | Bấm nút reset cạnh ô tìm | pliers | Ô nhập trống, tên sản phẩm ban đầu trở lại | [test](../tests/ui/test_catalog.py) | ui, regression |
| UI-04 | Sắp xếp | Đúng thứ tự theo lựa chọn | Danh sách có dữ liệu giá/tên khác nhau | Chọn từng tùy chọn và đọc tất cả giá/tên trang hiện tại | A–Z, Z–A, giá tăng, giá giảm | Thứ tự đúng chiều hiển thị | [test](../tests/ui/test_catalog.py) | ui, regression |
| UI-05 | Bộ lọc | Lọc theo danh mục/thương hiệu | Danh mục có mặt hàng thuộc nhóm | Chọn checkbox lấy từ dữ liệu sản phẩm hiện tại | Danh mục và thương hiệu động | Tất cả kết quả thuộc nhóm đã chọn | [test](../tests/ui/test_catalog.py) | ui, regression |
| UI-06 | Bộ lọc | Kết hợp danh mục và thương hiệu | Có sản phẩm thuộc cả hai nhóm | Chọn danh mục, rồi chọn thương hiệu tương ứng | Cặp danh mục/thương hiệu động | Mọi kết quả thuộc giao của hai nhóm | [test](../tests/ui/test_catalog.py) | ui, regression |
| UI-07 | Bộ lọc | Thanh trượt giá | Thanh trượt hiển thị | Focus núm trên, bấm PageDown, đọc giá | Giới hạn trên mới lấy từ slider | Núm dịch chuyển và mọi giá ≤ giới hạn | [test](../tests/ui/test_catalog.py) | ui, regression |
| UI-08 | Chi tiết | Thông tin nhất quán với thẻ | Có sản phẩm còn hàng | Chọn sản phẩm, đọc tên, giá và mô tả | Sản phẩm còn hàng đầu tiên | Tên và giá khớp, mô tả đủ nội dung | [test](../tests/ui/test_catalog.py) | smoke, regression |
| UI-09 | Chi tiết | Tăng và giảm số lượng | Trang chi tiết của mặt hàng còn hàng | Bấm nút tăng rồi giảm | 1 → 2 → 1 | Số lượng hiện đúng sau từng bước | [test](../tests/ui/test_catalog.py) | ui, regression |
| UI-10 | Điều hướng | Home từ Contact | Trang Contact đang mở | Bấm Home trên thanh điều hướng | Đường dẫn cấu hình | Đến trang chủ và thấy danh mục | [test](../tests/ui/test_catalog.py) | ui, regression |
| UI-11 | Tab mới | GitHub từ footer | Trang chủ có footer | Bấm GitHub, bắt sự kiện popup và đọc URL | Link GitHub của Toolshop | Tab mới điều hướng đến repo Toolshop | [test](../tests/ui/test_catalog.py) | ui, regression |
| UI-12 | Giỏ hàng | Kiểm tra giá và thành tiền một dòng | Đăng nhập bằng tài khoản riêng | Thêm một sản phẩm rồi mở giỏ | 1 sản phẩm động | Đúng sản phẩm, SL, đơn giá, thành tiền và tổng | [test](../tests/ui/test_cart.py) | smoke, regression |
| UI-13 | Giỏ hàng | Tổng của nhiều sản phẩm | Đăng nhập bằng tài khoản riêng | Thêm hai sản phẩm khác nhau rồi mở giỏ | 2 sản phẩm, SL 2 và 1 | Hai dòng và tổng đúng theo Decimal | [test](../tests/ui/test_cart.py) | ui, regression |
| UI-14 | Giỏ hàng | Thay đổi số lượng | Giỏ có một sản phẩm | Sửa số lượng và rời ô nhập | SL mới 3 | Thành tiền dòng và tổng bằng 3 × đơn giá | [test](../tests/ui/test_cart.py) | ui, regression |
| UI-15 | Giỏ hàng | Xóa mặt hàng cuối | Giỏ có một sản phẩm | Bấm nút xóa đúng dòng | Mặt hàng vừa thêm | Giỏ rỗng và có thông báo | [test](../tests/ui/test_cart.py) | ui, regression |
| UI-16 | Xác thực | Kiểm tra hai trường bắt buộc | Form login mở | Bấm Login khi cả hai trường trống | Trống | Lỗi bắt buộc cho email và password | [test](../tests/ui/test_accounts.py) | ui, regression |
| UI-17 | Xác thực | Từ chối đăng nhập sai | Email chưa đăng ký | Nhập email/mật khẩu sinh mới rồi bấm Login | Email UUID | Hiện lỗi và giữ trang login | [test](../tests/ui/test_accounts.py) | ui, regression |
| UI-18 | Xác thực | Đăng nhập hợp lệ | Đã tạo tài khoản riêng qua API | Nhập thông tin và đăng nhập | Tài khoản riêng | Đến Account và menu hiển thị tên khách | [test](../tests/ui/test_accounts.py) | smoke, regression |
| UI-19 | Xác thực | Đăng xuất | Tài khoản riêng đang đăng nhập | Mở menu và chọn Sign out | Phiên thử nghiệm hiện tại | Link Sign in hiển thị cho khách | [test](../tests/ui/test_accounts.py) | ui, regression |
| UI-20 | Xác thực | Đăng ký qua giao diện | Email sinh ngẫu nhiên chưa sử dụng | Điền form hợp lệ rồi bấm Register | Customer và địa chỉ thử nghiệm | Chuyển sang trang đăng nhập | [test](../tests/ui/test_accounts.py) | ui, regression |
| UI-21 | Hồ sơ | Đọc dữ liệu từ phiên đã lưu | Có storage state từ session fixture | Mở Account/Profile ở context mới | Tên/email đã đăng ký | Tên họ và email khớp tài khoản | [test](../tests/ui/test_accounts.py) | ui, regression |
| UI-22 | Hồ sơ | Cập nhật tên riêng | Tài khoản riêng có hồ sơ | Đổi tên, lưu và mở lại | Morgan | Tên hiển thị sau khi mở lại | [test](../tests/ui/test_accounts.py) | ui, regression |
| UI-23 | Tài khoản | Tái sử dụng phiên cho trang Account | Có storage state từ session fixture | Đi thẳng tới Account ở context khác | Tên tài khoản trong fixture | Ở trang Account và hiện tên khách | [test](../tests/ui/test_accounts.py) | ui, regression |
| UI-24 | Contact | Validation thông điệp và chủ đề | Form Contact mở | Gửi form rỗng | Trống | Hiện cả hai lỗi bắt buộc | [test](../tests/ui/test_contact.py) | ui, regression |
| UI-25 | Contact | Danh sách chủ đề hợp lệ | Form Contact mở | Đọc các tùy chọn có thể chọn | Chủ đề hỗ trợ | Các lựa chọn là chủ đề nghiệp vụ | [test](../tests/ui/test_contact.py) | ui, regression |
| UI-26 | Contact | Gửi tệp rỗng | Playwright tạo tệp tạm 0 byte | Điền form, chọn tệp, gửi và kiểm tra upload | empty.txt | Upload thành công và UI hiện xác nhận | [test](../tests/ui/test_contact.py) | ui, regression |
| API-01 | Status | Kiểm tra trạng thái dịch vụ | API truy cập được | GET /status | Không | 200, app Toolshop và version hợp lệ | [test](../tests/api/test_toolshop_api.py) | api, smoke, regression |
| API-02 | Danh mục API | Kiểm tra cấu trúc JSON | API có sản phẩm | GET /products và kiểm tra kiểu từng trường | Danh mục động | 200, pagination và dữ liệu có kiểu đúng | [test](../tests/api/test_toolshop_api.py) | api, regression |
| API-03 | Chi tiết API | Đọc một sản phẩm tồn tại | Đã lấy danh mục qua API | Lấy ID động, GET chi tiết và so sánh | ID được trả về từ danh mục | ID, tên và giá khớp với danh sách | [test](../tests/api/test_toolshop_api.py) | api, regression |
| API-04 | Chi tiết API | Tra cứu sản phẩm không tồn tại | Đã sinh định danh chưa dùng | GET chi tiết theo ID đã sinh | UUID | 404 và thông điệp not found | [test](../tests/api/test_toolshop_api.py) | api, regression |
| API-05 | Tìm kiếm API | Trả về kết quả phù hợp | Có mặt hàng pliers | GET /products/search | q=pliers | 200 và mọi tên sản phẩm khớp | [test](../tests/api/test_toolshop_api.py) | api, regression |
| API-06 | Đăng ký API | Tạo khách hàng | Email chưa đăng ký | POST /users/register và kiểm tra định danh | Customer tự sinh | 201, ID và thông tin nhận diện chính xác | [test](../tests/api/test_toolshop_api.py) | api, regression |
| API-07 | Xác thực API | Dùng bearer token đọc hồ sơ | Tài khoản thử nghiệm mới | POST login rồi GET /users/me | Token từ đăng nhập hợp lệ | 200, hồ sơ thuộc người đăng nhập | [test](../tests/api/test_toolshop_api.py) | api, regression |
| API-08 | Xác thực API | Từ chối email không tồn tại | Email ngẫu nhiên chưa dùng | POST /users/login | Email ngẫu nhiên | 401 và không phát token | [test](../tests/api/test_toolshop_api.py) | api, regression |
| API-09 | Hồ sơ API | Yêu cầu xác thực | Chưa có bearer token | GET /users/me | Không | 401 và không trả hồ sơ | [test](../tests/api/test_toolshop_api.py) | api, regression |
| MOCK-01 | Chặn ảnh | Danh mục vẫn tìm kiếm được | Context mới và đã đăng ký route | Chặn ảnh, bắt requestfailed, tìm sản phẩm | pliers | Có request bị chặn và vẫn hiện kết quả | [test](../tests/mocking/test_catalog_mocking.py) | mocking, regression |
| MOCK-02 | Giả lập | API tìm kiếm trả kết quả rỗng | Route khớp URL API tìm kiếm | Mở danh mục, giả lập phản hồi tìm kiếm rỗng rồi tìm pliers | JSON data rỗng | Route được gọi, hiện thông báo và 0 thẻ | [test](../tests/mocking/test_catalog_mocking.py) | mocking, regression |
| BDD-01 | Đặt hàng | Search → Chi tiết → Giỏ → Thanh toán | Tài khoản riêng đã đăng nhập | Tìm sản phẩm, chọn SL, điền địa chỉ, xác nhận COD | pliers × 1, hammer × 2 | Xác nhận đơn và có số invoice | [test](../tests/bdd/step_defs/test_purchase_steps.py) | bdd, regression |
