# Ma trận yêu cầu

Đối chiếu đề cuối kỳ mục 3.1–3.13. Workspace ban đầu có ma trận sơ bộ và môi trường chạy, chưa có mã kiểm thử, commit, thư mục Toolshop mẫu hoặc workflow mẫu. Cấu hình Docker lấy cấu trúc runtime từ [Toolshop upstream](https://github.com/testsmith-io/practice-software-testing#using-the-docker-containers), dùng image chính thức theo digest. [Báo cáo cuối](FINAL_REPORT.md) ghi kết quả từng trình duyệt và các giới hạn.

| Mã | Tiêu chí nghiệm thu | Triển khai / test case | Trạng thái | Bằng chứng |
|---|---|---|---|---|
| 3.1 | BasePage, locator thuộc tính, ưu tiên `data-test`, assertion ở test | `pages/`, `components/`, `conftest.py` | PASS | Ruff, compile, các nhóm UI đã thực thi |
| 3.2 | ≥12 UI, đủ 6 nhóm, slider, upload 0 byte, tab mới | UI-01–26 trong `tests/ui/` | PASS | 26 hàm, 32 instance UI trực tiếp mỗi browser; bảng test và report |
| 3.3 | ≥2 ca parametrize, ≥1 lấy JSON/CSV | UI-02, UI-04, UI-05, `data/search.json` | PASS | Collect cho thấy các instance tìm kiếm, sort và filter riêng |
| 3.4 | Session/function, đăng nhập tái sử dụng file, context mới, ≥3 marker | `conftest.py`, `pytest.ini`, UI-21, UI-23 | PASS | Hai test đọc phiên tái sử dụng; smoke/BDD chạy 7/7 trên Chromium |
| 3.5 | ≥5 API bằng APIRequestContext, ≥2 method, 4xx, schema/type, bearer auth | API-01–09, `api/toolshop_api.py` | PASS | Báo cáo API gồm các ca GET, POST, 401/404 và đọc hồ sơ có token |
| 3.6 | Chặn tài nguyên và mock response, kiểm chứng UI | MOCK-01–02 | PASS | Trace chặn request ảnh và assertion danh sách sau mock |
| 3.7 | Gherkin Outline + Examples, gọi lại POM | BDD-01, `tests/bdd/` | PASS | Hai ví dụ COD sinh invoice trên PROD |
| 3.8 | Repo public, gitignore, main bảo vệ, ≥3 PR đã merge có CI, commit từng thành viên | `.gitignore`, repository GitHub | PARTIAL | Repo công khai, chưa có ref main, danh sách PR công khai rỗng |
| 3.9 | Ba trigger, Ubuntu matrix, fail-fast false, Toolshop Docker | `.github/workflows/ci.yml`, `toolshop/` | PARTIAL | actionlint, Compose config, Bash syntax đạt; chưa có Docker daemon/GitHub run |
| 3.10 | HTML độc lập, trace/screenshot khi fail, artifact luôn upload, theo browser, retention ngắn | Workflow và pytest-playwright | PARTIAL | HTML, screenshot, trace thật ở local; upload workflow chưa thực thi |
| 3.11 | xdist local; CI rerun hữu hạn và giới hạn worker | requirements, CI, báo cáo thời lượng | PASS | Đã chạy xdist hai worker và `--reruns 1`; ghi rõ các lượt lỗi hạ tầng |
| 3.12 | Bộ test PROD xanh, BUGGY dùng cùng suite, job riêng continue-on-error | Workflow, cấu hình env, báo cáo | PARTIAL | PROD 45/45 mỗi browser; BUGGY 25 đạt, 20 fail; job GitHub BUGGY chưa chạy |
| 3.13 | ≥5 hành vi sai riêng, xanh PROD, đỏ BUGGY, có bằng chứng tái hiện | [BUG_REPORT.md](BUG_REPORT.md) | PASS | 9 lỗi riêng được xác minh bằng test và ảnh/trace |

`PASS` chỉ xác nhận bằng chứng đã có cho tiêu chí tương ứng. Các hạng mục GitHub, Docker runtime và upload được đánh dấu theo trạng thái đã quan sát.
