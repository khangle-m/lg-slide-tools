# LG slide tools

**Chỉ chia sẻ gói LG:** gửi file `lg-slide-kit-v0.2.1.zip` cho người nhận. Họ upload vào Claude và không cần đăng nhập GitHub hoặc có quyền với kho lưu trữ của bạn. Xem [SHARING.md](SHARING.md). Cài từ GitHub marketplace công khai là một lựa chọn khác, không phải điều kiện để dùng gói ZIP.

Bộ skill độc lập giúp Claude tạo và chỉnh slide theo phong cách LG cho **nhiều chủ đề công việc**: báo cáo kinh doanh, nghiên cứu, proposal, chiến lược, roadmap, quy trình, sản phẩm, giải thích kỹ thuật, đào tạo và eCRM.

**Nhận diện dùng chung; bố cục thay đổi theo nội dung.** Các ô KPI và phần kế hoạch tháng của eCRM chỉ xuất hiện khi đúng nhu cầu. Với topic mới, skill chọn cấu trúc theo câu hỏi người đọc cần được trả lời.

Đây là dự án cá nhân, không phải bộ brand guideline chính thức hoặc sản phẩm được LG bảo trợ.

![Các layout mẫu](plugins/lg-slide-kit/skills/lg-business-slides/assets/layout-preview.webp)

## Cài vào Claude web/Desktop hoặc Cowork

1. Tải [lg-slide-kit-v0.2.1.zip](https://github.com/khangle-m/lg-slide-tools/raw/refs/heads/main/downloads/lg-slide-kit-v0.2.1.zip) từ thư mục downloads.
2. Trong Claude, vào **Plugins → Add → Upload plugin**, rồi chọn ZIP.
3. Mở chat mới, yêu cầu áp dụng LG business slides và gửi nội dung/template của bạn.

Bạn cũng có thể chọn **Add marketplace**, thêm `https://github.com/khangle-m/lg-slide-tools`, rồi cài `lg-slide-kit`.

Nếu giao diện còn dùng **Customize → Skills**, tải [lg-business-slides-v0.2.1.zip](https://github.com/khangle-m/lg-slide-tools/raw/refs/heads/main/downloads/lg-business-slides-v0.2.1.zip) và dùng chức năng upload skill. Gói này có đúng một thư mục skill ở gốc.

## Cài vào Claude Code

```text
/plugin marketplace add khangle-m/lg-slide-tools
/plugin install lg-slide-kit@lg-slide-tools
```

Dùng trực tiếp:

```text
/lg-slide-kit:lg-business-slides Tạo 4 slide giải thích quy trình này cho quản lý. Dùng style LG, giữ đủ các bước và các điểm quyết định, xuất PowerPoint chỉnh sửa được.
```

Cài thủ công: copy thư mục `plugins/lg-slide-kit/skills/lg-business-slides/` vào `~/.claude/skills/` hoặc `.claude/skills/` của dự án. Khi đó gọi `/lg-business-slides`.

Quyền của tổ chức có thể giới hạn việc cài. Để tạo file, Claude cần công cụ thực thi mã/tạo presentation phù hợp. Skill không tự cấp quyền truy cập dữ liệu hoặc cài một engine tạo PowerPoint.

## Dùng cho topic nào?

| Nhu cầu | Cấu trúc gợi ý |
| --- | --- |
| Báo cáo kinh doanh/vận hành | Kết quả, so sánh, trend/variance, nguyên nhân có bằng chứng, phản hồi |
| Market/audience research | Câu hỏi nghiên cứu, phát hiện, dữ liệu, phạm vi, hàm ý |
| Proposal/chọn giải pháp | Mục tiêu, tiêu chí, các lựa chọn, trade-off, khuyến nghị |
| Chiến lược | Kết quả mong muốn, các lựa chọn ưu tiên, initiatives, cách đo tiến độ |
| Roadmap/kế hoạch | Thời gian, workstream, milestone, dependency, owner |
| Quy trình | Bước, điểm quyết định, trách nhiệm, đầu vào/đầu ra |
| Sản phẩm/dịch vụ | Nhu cầu, khả năng, bằng chứng, khác biệt và giới hạn |
| Kỹ thuật | Thành phần, luồng dữ liệu, ranh giới, cơ chế và giới hạn |
| Đào tạo | Mục tiêu học, hướng dẫn hoặc ví dụ, kiểm tra hiểu đúng |
| Issue/root cause | Triệu chứng, bằng chứng, nguyên nhân/giả thuyết, cách xử lý |
| Ý tưởng định tính/creative | Ý tưởng chính, rationale, minh họa, cách áp dụng |
| eCRM/testing | Pattern chuyên biệt, định nghĩa chỉ số và attribution hiện tại |

Catalog là điểm xuất phát. Topic chưa có mẫu vẫn có thể dùng chung hệ nhận diện và một cấu trúc mới. Chất lượng thực tế còn phụ thuộc nội dung nguồn, công cụ và việc kiểm tra đầu ra. Bộ skill không đưa ra cam kết rằng mọi đầu ra cho mọi topic đều chính xác.

## Có gì trong bộ cài?

- Một skill chính `lg-business-slides`, có hướng dẫn chọn bố cục theo mục đích.
- Bộ quy tắc nhận diện, văn phong, bằng chứng và kiểm tra chất lượng.
- Hướng dẫn thích ứng với chủ đề mới; eCRM nằm trong reference riêng, chỉ đọc khi liên quan.
- **12 slide PowerPoint mẫu chỉnh sửa được**, gồm cover và 11 ví dụ trên nhiều loại nội dung. [Xem danh mục](plugins/lg-slide-kit/skills/lg-business-slides/references/layout-index.md).
- Công cụ Python đọc khổ, font, cỡ chữ và cấu trúc cơ bản của PPTX.
- Tình huống nghiệm thu có đầu vào giả lập để thử trên Claude.

Các slide mẫu dùng Arial, dữ liệu và tình huống giả lập. Không chứa báo cáo nội bộ, ảnh hệ thống, dữ liệu khách hàng, logo hoặc file font LG. Khi có template bắt buộc, template đó quyết định; skill không tự thay bằng mẫu của thư viện.

## Prompt mẫu

**Proposal:**

> Tạo 5 slide proposal cho một quy trình chăm sóc khách hàng. Áp dụng LG business slides. Trình bày vấn đề, hai phương án, lựa chọn đề xuất, roadmap và cách đo thành công. Chỉ dùng thông tin trong brief đính kèm.

**Kỹ thuật:**

> Giải thích kiến trúc trong tài liệu này thành 3 slide theo style LG cho quản lý không chuyên. Giữ đúng luồng dữ liệu và ranh giới hệ thống, dùng sơ đồ chỉnh sửa được.

**Training:**

> Tạo 4 slide hướng dẫn nhân viên mới xử lý yêu cầu dịch vụ theo quy trình này. Mỗi slide có mục tiêu rõ, ví dụ hoặc bước thực hiện, và điểm cần kiểm tra.

**Sửa giới hạn:**

> Chỉ sửa câu tiếng Anh và logic phần kết luận trên slide này. Giữ nguyên số, nội dung các phần khác và layout.

## Source và gói cài

- [Toàn bộ source ZIP](https://github.com/khangle-m/lg-slide-tools/raw/refs/heads/main/downloads/lg-slide-tools-v0.2.1-source.zip)
- [Checksum](downloads/CHECKSUMS.txt)
- [PowerPoint mẫu](plugins/lg-slide-kit/skills/lg-business-slides/assets/layout-examples.pptx)

## Build và kiểm tra

Từ thư mục repo, dùng Python 3.9+:

```bash
python3 scripts/package.py --check
python3 scripts/package.py
```

ZIP skill, plugin, source và checksum nằm trong `dist/`. Script chỉ đóng gói các file được liệt kê tường minh. Nếu có Claude Code, kiểm tra thêm:

```bash
claude plugin validate ./plugins/lg-slide-kit
claude plugin validate .
claude --plugin-dir ./plugins/lg-slide-kit
```

[VALIDATION.md](VALIDATION.md) tách rõ kiểm tra cấu trúc, thư viện slide và những kiểm thử trên Claude chưa thực hiện. [Các tình huống nghiệm thu](evals/acceptance-cases.json) là bộ test thủ công, không phải cấu hình tự chạy của `claude plugin eval`.

## Giấy phép và nguồn

Phần hướng dẫn, mã và ví dụ mới dùng [MIT](LICENSE). Quyền đối với logo, font, template và dữ liệu người dùng cung cấp giữ nguyên theo nguồn của họ. Xem [third-party notices](THIRD_PARTY_NOTICES.md).

Định dạng skill/plugin được đối chiếu ngày 17/12/2026 với [Agent Skills](https://agentskills.io/specification), [Claude plugins](https://claude.com/docs/plugins/build), [Claude Code skills](https://code.claude.com/docs/en/skills) và [marketplace](https://code.claude.com/docs/en/plugins/create-marketplace).
