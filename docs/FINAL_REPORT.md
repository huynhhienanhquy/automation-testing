# Báo cáo nghiệm thu Toolshop Automation

Ngày kiểm tra 02/12/2026. Kiểm thử trực tiếp các môi trường thực hành Toolshop. Mã triển khai nằm trong workspace và giữ nguyên bộ assertion nghiệp vụ khi chuyển môi trường.

## Phạm vi triển khai

| Nhóm | Số kịch bản | Instance mỗi lượt |
|---|---:|---:|
| UI trực tiếp | 26 | 32 |
| REST API | 9 | 9 |
| Mocking UI | 2 | 2 |
| BDD mua hàng | 1 | 2 |
| **Tổng** | **38** | **45** |

UI trải đủ sáu nhóm trong đề, có giá slider, tệp 0 byte và xác minh tab mới. Search đọc JSON; sort và filter chạy nhiều biến thể. REST API dùng GET và POST, kiểm tra JSON, negative 401/404 và đọc hồ sơ bằng bearer token. Gherkin dùng hai bộ dữ liệu và xác nhận số hóa đơn cho COD.

Đã tạo POM, component, cấu hình, API layer, fixture, dữ liệu JSON, suite và Gherkin, workflow, Compose, README, test cases, tài liệu kiến trúc, báo cáo BUGGY và ảnh bằng chứng. Ma trận yêu cầu ban đầu được cập nhật theo bằng chứng. [README](../README.md) · [Danh mục test](TEST_CASES.md) · [Kiến trúc](ARCHITECTURE.md).

## Kết quả thực thi

Bảng bên dưới ghi kết quả nghiệm thu ban đầu từ JUnit và log. Một lần chạy sau đó dùng mặc định cũ của pytest-playwright và dọn cả thư mục `test-results/`. Cấu hình mới chỉ dọn thư mục con dành cho artifact của trình duyệt. Ảnh bằng chứng trong `docs/screenshots/` vẫn mở được.

| Môi trường | Đạt | Fail | Lỗi setup | Skip | Rerun | Thời lượng |
|---|---:|---:|---:|---:|---:|---:|
| PROD Chromium | 45 | 0 | 0 | 0 | 0 | 220,90 giây |
| PROD Firefox | 45 | 0 | 0 | 0 | 0 | 229,05 giây |
| PROD WebKit | 45 | 0 | 0 | 0 | 0 | 224,63 giây |
| BUGGY Chromium | 25 | 20 | 0 | 0 | 0 | 324,61 giây |

Các lượt cuối dùng một worker để giảm tranh tài nguyên máy. Các lượt chẩn đoán dùng hai worker và đã kiểm tra cấu hình chạy song song. Đối với PROD, các lượt cuối cho phép một rerun. BUGGY ghi kết quả lần chạy đầu. Trace và screenshot thật được giữ với các ca lỗi.

Các test call lâu nhất theo log từng lượt

- PROD Chromium · 18,57 giây ở pha call của `test_product_quantity_increment_and_decrement_display_selected_count`
- PROD Firefox · 16,33 giây ở pha call của `test_an_isolated_customer_places_a_cashondelivery_order[pliers-1]`
- PROD WebKit · 15,66 giây ở pha call của `test_an_isolated_customer_places_a_cashondelivery_order[pliers-1]`
- BUGGY Chromium · 20,19 giây ở pha call của `test_profile_saved_session_displays_registered_identity[chromium]`

Lượt bổ sung smoke + BDD đạt 7/7. `--collect-only -m regression` thu 45 instance và `--collect-only -m api` thu 9 instance.

BUGGY có 9 lỗi nghiệp vụ đã xác minh, bao phủ 15 instance thất bại. Năm instance còn lại được ghi là UNCONFIRMED. [Báo cáo lỗi](BUG_REPORT.md).

### Chạy lại sau khi tách thư mục xuất báo cáo

| Môi trường | Đạt | Fail | Lỗi setup | Báo cáo mới |
|---|---:|---:|---:|---|
| PROD Chromium | 44 | 1 | 0 | [HTML](../test-results/prod.html) · [JUnit](../test-results/prod.xml) |
| PROD Firefox | 45 | 0 | 0 | [HTML](../test-results/prod-firefox.html) · [JUnit](../test-results/prod-firefox.xml) |
| PROD WebKit | 45 | 0 | 0 | [HTML](../test-results/prod-webkit.html) · [JUnit](../test-results/prod-webkit.xml) |
| BUGGY Chromium | 25 | 20 | 0 | [HTML](../test-results/buggy.html) · [JUnit](../test-results/buggy.xml) |
| PROD Chromium, kiểm tra riêng BDD | 2 | 0 | 0 | [HTML](../test-results/prod-bdd-recheck.html) · [JUnit](../test-results/prod-bdd-recheck.xml) |

Ca mua búa chờ quá thời gian ở nút tiếp tục thanh toán trong lượt toàn bộ. Cả hai ca BDD đạt khi chạy lại riêng. Hai báo cáo giữ kết quả của từng lượt.

## Hồi quy BUGGY

[BUG_REPORT.md](BUG_REPORT.md) ghi các lỗi đã đối chiếu, bước tái hiện, kết quả mong đợi, thực tế và ảnh hoặc trace. Gộp các lỗi chung nguyên nhân quan sát được. So sánh 4xx, 5xx và lỗi hạ tầng theo bằng chứng của từng request. Khác biệt route, phiên, schema địa chỉ, kiểu ID và cơ chế cart được mô tả trong báo cáo.

## Kiểm tra mã và hiệu năng

- `ruff check .`, compile Python, pytest collect với strict markers, actionlint và Bash syntax đều đã chạy. Compose kiểm tra cấu hình thành công. Workspace có `.gitignore` cho dữ liệu sinh, cache, browser traces và môi trường ảo.
- Làm rõ thời điểm DOM sẵn sàng bằng network events và `expect`. Tách dữ liệu danh mục khỏi ID cố định. Các ca mua sử dụng dữ liệu chi tiết mới nhất để giảm sai lệch tồn kho trên môi trường công khai.
- Đã sửa các nguyên nhân thất bại của test trong các lượt phát triển gồm cách đọc nested category/brand, định thời image route, selector trạng thái rỗng và việc địa chỉ checkout bị gán lại khi postcode lookup hoàn tất.
- Lượt Chromium ban đầu ghi 38 đạt, 5 lỗi, 140,90 giây với 43 instance. Những lượt sau tăng lên 45 instance. Số worker, tài nguyên máy và phản hồi dịch vụ thay đổi giữa các lượt nên thời lượng này được dùng để chẩn đoán, chưa đủ để quy mức cải thiện phần trăm.
- Những lượt trung gian Firefox từng nhận HTTP 500 khi đăng ký. Trong trace chi tiết sản phẩm của một ca khác, sản phẩm đã có trong danh mục nhưng GET chi tiết trả 404. Một trace BDD cho thấy dữ liệu danh sách báo còn hàng trong khi detail báo hết hàng. Báo cáo tách các quan sát này khỏi số lỗi BUGGY.
- Có bằng chứng rerun ở các lượt chẩn đoán. Ví dụ một lượt Firefox trung gian có 4 rerun, 1 fail và 2 lỗi setup. Kết quả sạch ở lượt cuối chỉ xác nhận lượt đó.

## GitHub, Docker và phần cần nhóm thực hiện

Repo GitHub công khai. Remote chưa có ref main và chưa có PR hay Actions run khi kiểm tra. Phân công trong README là chỗ điền họ tên/MSSV của nhóm. [Repository](https://github.com/huynhhienanhquy/automation-testing) · [Actions](https://github.com/huynhhienanhquy/automation-testing/actions).

Workflow đã khai báo push main, pull request, workflow dispatch, ba browser Ubuntu độc lập và job BUGGY riêng. Image Toolshop được ghim theo digest đã xác minh qua registry. actionlint, Docker Compose config và Bash syntax đã qua. Kiểm tra Docker Compose kết nối engine trả lỗi vì Windows thiếu pipe `docker_engine`. Vì vậy chưa có bằng chứng khởi động dịch vụ Docker, CI upload artifact, CI badge hoạt động hoặc ảnh kết quả CI. Ảnh Trace Viewer là bằng chứng thật từ lượt local. [Toolshop upstream](https://github.com/testsmith-io/practice-software-testing#using-the-docker-containers).

1. Nhóm xác nhận phân công và tạo commit thật để có nhánh main, rồi bật branch protection với review và checks PROD tương ứng.
2. Thực hiện tối thiểu ba PR, trình bày phạm vi, test, CI và review trước khi merge. Giữ commit của từng thành viên để vấn đáp.
3. Sau CI run đầu tiên, thêm badge thật, ảnh workflow, liên kết các artifact PROD/BUGGY và phân loại lỗi hạ tầng nếu BUGGY không truy cập được từ runner công khai.

## Đối chiếu thang điểm

| Tiêu chí | Điểm tối đa | Mức có bằng chứng hiện tại |
|---|---:|---|
| Page Object Model | 1,0 | Đủ mã và kiểm thử địa phương |
| UI | 1,5 | Đủ nhóm, số lượng và ba thao tác bắt buộc |
| Data-driven và fixtures | 0,5 | Có tham số hóa, JSON và storage state |
| API | 1,0 | 9 ca bao phủ các điều kiện bắt buộc |
| Route/mocking | 0,5 | Bằng chứng cục bộ cho hai hành vi route |
| BDD | 0,5 | Hai ví dụ mua hàng có xác nhận đơn trên PROD |
| Git/GitHub | 0,5 | Public và ignore đã xác minh, PR và main protection đang chờ |
| CI/CD và artifact | 1,0 | Cấu hình và bằng chứng local đã kiểm tra, workflow thực tế đang chờ |
| Regression BUGGY | 1,5 | Đủ số lỗi đã xác minh để đối chiếu mốc từ 5 lỗi |
| Vấn đáp cá nhân | 2,0 | Tài liệu hỗ trợ, do giảng viên chấm riêng |

Ước lượng phần nhóm có bằng chứng cục bộ khoảng 6,5/8 nếu các ca được giảng viên công nhận theo rubric. Chưa cộng các mục GitHub và CI/CD đang chờ, hoặc điểm vấn đáp. [Ma trận chi tiết](REQUIREMENTS_CHECKLIST.md).
