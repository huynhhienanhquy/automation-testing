# Kiến trúc và chuẩn bị vấn đáp

## Playwright và Page Object Model

Browser là tiến trình trình duyệt, browser context là phiên tách cookie/storage, Page là một tab. Pytest-playwright dùng lại tiến trình browser trong mỗi worker và cung cấp context độc lập cho từng test. Locator Playwright tự chờ các điều kiện như hiển thị, ổn định và được bật. `expect` lấy lại trạng thái đến khi điều kiện đạt hoặc hết timeout.

`BasePage.open` dùng cấu hình để xây URL. `HomePage` quản lý truy vấn danh mục, `ProductPage` quản lý thao tác số lượng, còn `CartLine` giới hạn locator trong đúng dòng sản phẩm. Page Object khai báo locator ở cấp lớp bằng `by_test_id` hoặc `@property`. Khi gọi, locator được tạo từ đúng `Page` hoặc dòng giỏ của instance hiện tại. Những locator phụ thuộc phiên bản đặt lựa chọn trong property. Assertion nằm trong test và step BDD.

Danh mục PROD dùng HTTP QUERY cho UI còn BUGGY dùng GET. `HomePage` chờ đúng URL và loại request cho hai bản. Test kiểm chứng tên và giá từ các thẻ đã render. Ca footer lấy đích từ href rồi bắt popup; chỉ phản hồi điều hướng GitHub được giả lập để ca này không phụ thuộc tải website bên thứ ba. Ca sắp xếp chọn theo nhãn khách nhìn thấy và tự sắp xếp giá hoặc tên để xác định thứ tự mong đợi.

## Fixture và dữ liệu

Fixture session giữ APIRequestContext và giải phóng sau worker. Fixture function tạo tài khoản UUID/mật khẩu sinh ngẫu nhiên cho test có thay đổi dữ liệu. API layer thực hiện request, test kiểm tra status và body. `Customer.registration` chuyển địa chỉ sang schema tương ứng. Ca token gọi `/users/me` với bearer token và so sánh danh tính đã đăng ký. Search đọc JSON, còn sort và filter dùng parametrize cho các hành vi có cùng quy trình. Các ca mua xác nhận tồn kho bằng endpoint chi tiết trước khi chọn. [Swagger PROD](https://api.practicesoftwaretesting.com/api/documentation) · [Swagger BUGGY](https://api-with-bugs.practicesoftwaretesting.com/api/documentation).

Hai ca đọc hồ sơ/tài khoản nhận một snapshot phiên đăng nhập được tạo ở scope session. PROD lưu auth token ở localStorage, được Playwright ghi trong storage state. BUGGY lưu token ở sessionStorage, fixture chỉ lấy khóa auth-token rồi phục hồi đúng origin bằng init script. Mỗi test có context mới. Mỗi xdist worker tạo snapshot riêng nếu chạy ca dùng fixture này và dùng thư mục tạm của worker, do đó số lần đăng nhập setup phụ thuộc phân phối test. Test ghi dùng tài khoản riêng vì context mới chỉ cô lập phía browser, còn dữ liệu hồ sơ và đơn hàng nằm trên server.

## Mocking, BDD và báo cáo

Route blocking ghi nhận URL đã abort và sự kiện requestfailed, rồi kiểm chứng có thể tìm sản phẩm. Route mock fulfill JSON rỗng cho endpoint tìm kiếm sau khi mở danh mục và yêu cầu UI bỏ các thẻ cũ, hiển thị 0 kết quả. Hai test có context tách biệt. Scenario Outline dùng hai dòng Examples để chạy cùng quy trình đặt đơn: tìm, chọn sản phẩm, thêm đúng lượng, điền billing và xác nhận COD. Bước Then kiểm tra số hóa đơn.

Trace ghi network, snapshot và thao tác browser theo thời gian. `new_context` do pytest-playwright cung cấp cho context nhận storage state để plugin quản lý artifact. CI lưu trace và screenshot của các ca lỗi trên Docker. Với BUGGY công khai, workflow lưu screenshot và trace của các ca không dùng phiên đăng nhập. Mở trace rồi xem Call, DOM snapshot và Network quanh assertion lỗi.

## CI và ổn định

Branch protection áp dụng khi main tồn tại được cấu hình trên GitHub, sau đó PR có mô tả và kết quả CI trước merge. Ma trận CI chạy độc lập ba browser trên Ubuntu, mỗi job có Docker riêng và `fail-fast: false`. Job BUGGY giữ bộ test và kết nối môi trường thật. `continue-on-error` giới hạn trong job đó để các lỗi hồi quy BUGGY không chặn kiểm tra PROD.

CI đặt hai worker nhằm giữ thời gian của suite có nhiều browser context trong giới hạn tài nguyên runner. PROD cho phép một rerun, BUGGY giữ kết quả lần đầu để phân tích. Autowait giải quyết chờ phần tử, timeout action 12 giây, navigation 20 giây, expectation mặc định 8 giây và API 15 giây để tách các loại chậm. `--durations=10` hiển thị 10 pha kiểm thử chậm nhất. Rerun thành công cần soi trace hoặc log lần đầu để tìm nguyên nhân trước khi đánh giá ổn định.

Khi vấn đáp, chọn một ca BUGGY, chỉ rõ điều kiện chờ và kỳ vọng nghiệp vụ của ca đó, xem kết quả đối chiếu trên PROD, rồi mở bằng chứng để đọc giá trị thực tế. Lỗi cùng nguyên nhân được gộp. Các khác biệt như hash route, kiểu ID và việc BUGGY dùng giỏ phía trình duyệt được giải thích qua cấu hình và hợp đồng, còn lỗi hành vi giỏ hàng được đánh giá từ dữ liệu hiển thị.
