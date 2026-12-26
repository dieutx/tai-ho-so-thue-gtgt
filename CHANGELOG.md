# Changelog

## [Unreleased]

## [2.1.6] — 2026-12-26

- Bảng và chi tiết tờ khai hiển thị lần nộp, loại chính thức hoặc bổ sung và
  số lần bổ sung khi cổng cung cấp.
- Chọn nhiều tờ khai để xuất một ZIP riêng cho mỗi lần nộp, kèm phản hồi
  tương ứng. Giữ nguyên tệp đã có và báo các hồ sơ thiếu tệp.

- Giữ tờ khai đã nộp trên eTax và Dịch vụ công trong danh sách tra cứu ngay cả
  khi cổng không cung cấp tệp, kể cả tờ khai quyết toán thuế TNCN.
- Thêm bộ lọc “Không có tệp” và hiển thị trạng thái này khi mở lại danh mục
  hoặc xuất Excel. Tải hàng loạt bỏ qua các hồ sơ này và không tính là tải lỗi.
- Trên Dịch vụ công, nếu cổng chỉ xác nhận thiếu tệp ở bước xem chi tiết hoặc
  tải, ứng dụng cập nhật trạng thái ở bước đó. Vẫn tải được tờ khai chính khi
  không có phụ lục.

- Lỗi SSL/TLS khi kết nối cổng thuế hiển thị mã chẩn đoán và hướng xử lý:
  phân biệt chứng chỉ hết hạn/chưa có hiệu lực, sai tên miền, thiếu CA tin cậy
  và lỗi bắt tay TLS. Báo cáo health giữ mã lỗi; không xuất nội dung ngoại lệ
  có thể chứa token và vẫn xác minh chứng chỉ HTTPS như trước.
- Bản Windows xác minh HTTPS bằng kho chứng chỉ Windows giống Chrome/Edge,
  tương thích CA do phần mềm bảo mật hoặc mạng doanh nghiệp quản lý mà không
  tắt kiểm tra chứng chỉ.

## [2.1.5] — 2026-11-05

- Bố cục gọn hơn: toolbar một hàng khi đủ rộng, ngày tùy chỉnh trong popup,
  preset thêm 3/6 tháng; ba tab hồ sơ giảm khoảng 57–58% control thường trực,
  tab XML giảm 39% khi chưa tra cứu.
- Tác vụ theo ngữ cảnh: menu thao tác ở từng dòng, “Chỉ tra cứu” cạnh nút
  chính, tải chưa tải/thử lại/kiểm tra tệp gộp trong “Bộ lọc / Thao tác”;
  tra cứu và menu dòng bị chặn khi tác vụ đang chạy.
- Phản hồi CQT mở trong cửa sổ riêng, đóng bằng Esc/X và giữ nguyên tìm kiếm;
  drawer rộng tối đa 400px, chuyển overlay khi cửa sổ hẹp, giữ selection.
- Thư mục lưu, thay đổi thư mục, cài đặt, lịch sử và giới thiệu vào menu cài
  đặt; phiên bản ẩn khỏi header; công cụ nâng cao chia nhóm, giữ đủ handler.
- XML viewer thu gọn nguồn kỹ thuật vào mục mở rộng và giới hạn kích thước
  theo màn hình; giữ sao chép, lưu và mở bằng ứng dụng mặc định.
- Chuyển tab ở cửa sổ nhỏ không còn đẩy khung ra ngoài màn hình do badge
  nguồn dài hiện tạm thời.
- Quét dải ngày dài 2018–2026: TB01/AC và TB03/AC được nhận là tờ khai;
  trang legacy “chưa được phân quyền” trả `AUTH_FUNCTION_NOT_PERMITTED` và
  được coi là chức năng bị bỏ qua thay vì lỗi tài khoản;
  `GDT_RUN_BUDGET_SECONDS` cho phép nới hạn mức 30 phút của một lượt chạy.
- Bổ sung test cho bố cục mới, menu ngữ cảnh, sao chép đúng hồ sơ sau khi đổi
  dòng và các nhánh legacy ở trên.

## [2.1.4 — cập nhật lại asset] — 2026-11-04

- Mỗi lần mở ứng dụng mặc định tra cứu **30 ngày gần nhất**, tính cả hôm nay;
  có lựa chọn nhanh để quay lại khoảng này. Giữ kỳ đang chọn khi chuyển tab
  hoặc hoàn tất tác vụ trong cùng phiên.
- Chọn **Doanh nghiệp / Cá nhân** bằng hai nút phân đoạn luôn hiển thị;
  khởi động ở Doanh nghiệp, đổi loại vẫn tách phiên đăng nhập và kho hồ sơ.
- Tải chưa tải, thử lại và cập nhật hồ sơ đã chọn tra cứu trực tiếp từng mã;
  dùng trường riêng của DVC, Thuế điện tử doanh nghiệp và cá nhân. Không quay
  về quét các trang khác khi cổng không lọc đúng mã.
- Thêm **Cập nhật đã chọn** và **Cập nhật hồ sơ này** để lấy lại trạng thái CQT,
  phản hồi đính kèm và tải tệp còn thiếu; dùng lại tệp đã có hợp lệ.
- Trạng thái từ cổng được ưu tiên hơn XML phản hồi cũ. Đọc mốc xử lý mới nhất
  trong chi tiết DVC, lưu thời điểm cập nhật; phân biệt chờ chấp nhận với đã chấp nhận.
- Nhận đúng XML tờ khai của mẫu cá nhân **01/BĐS** có tên kép
  “Thông báo doanh thu/Tờ khai thuế”, dùng cùng quy tắc khi tải và dùng lại tệp.
- Tab Thông báo thuế dùng **Xem file**, mở tệp bằng ứng dụng mặc định.
- Thông báo bản mới tự mở cửa sổ có nội dung thay đổi, thời gian phát hành,
  liên kết GitHub và lựa chọn tải hoặc bỏ qua.
- GitHub là nơi duy trì mã nguồn và phát hành; GitLab cũ được lưu trữ và có
  thông báo chuyển địa chỉ.

## [2.1.4] — 2026-11-03

- Hợp nhất các sửa lỗi DVC trên GitHub với bản sửa kho cá nhân 2.1.3;
  giữ giải mã ZIP JSON/base64, nhận lỗi mật khẩu HTTP 200/status 401,
  phân trang cá nhân và các định dạng thông báo TBTNhan/THONGBAO/XLSX.
- Thống nhất CLI và desktop: tờ khai cá nhân đi theo cutoff, tôn trọng
  `--enable-dvc`/cấu hình môi trường; thông báo độc lập dùng cổng cá nhân cũ.
- Desktop kiểm tra và dùng lại đúng ZIP chứa thông báo trong danh sách hồ sơ,
  dùng chung quy tắc loại tài liệu với bộ lưu tệp.
- Nút Dừng hủy được khoảng chờ thử lại SystemError/HTTP 200 Too Many Requests.
- Kiểm tra XLSX thêm CRC, giới hạn số tệp/tỉ lệ nén và XML cấu trúc workbook;
  không ghi nhận tệp hỏng chỉ vì có tên thành phần Excel.
- Kho local báo rõ kết quả một phần khi một nhóm lỗi; lỗi đọc thuộc tính tệp
  không làm mất cả danh mục.
- Màn hình nhỏ: hướng dẫn danh sách trống không còn đè lên tiêu đề cột;
  tiêu đề xuất hiện lại khi có hồ sơ.
- Metadata build lấy phiên bản/SHA hiện tại, không commit tệp sinh tự động;
  buộc onefile, kiểm tra tag và lưu đủ EXE/checksum/manifest trong CI artifact.

## [2.1.3] — 2026-11-03

- Sửa bảng cá nhân trống sau khi tải: đọc đúng kho `ca-nhan` ở cả lúc đăng nhập,
  đổi kỳ và hoàn tất tác vụ. Giữ tách biệt với doanh nghiệp có cùng tên đăng nhập.
  Hồ sơ/tệp đã tải được đọc lại, không cần tải lại.
- Giữ trạng thái lỗi tải khi đọc kho local để hồ sơ lỗi vẫn hiện đúng bộ lọc.
- Thêm kiểm thử GUI với 24 hồ sơ cá nhân và kiểm chứng cùng luồng trong EXE.

## [2.1.2] — 2026-11-03

- Cá nhân: ưu tiên DVC từ mốc chuyển nguồn; kỳ trước dùng canhan.gdt.gov.vn.
  Không ép mọi kỳ sang cổng cũ. Đăng nhập DVC dùng đối tượng CN, CAPTCHA 5 ký tự,
  giữ phiên giữa tra cứu/tải và chỉ xác thực lại một lần khi hết phiên.
- Nhận diện đúng thông báo DVC “Thông tin tài khoản hoặc mật khẩu không đúng”;
  dừng thử lại và báo lỗi tài khoản thay vì lỗi phản hồi chưa xác định.
- CLI nhận `--account-type CN`; tờ khai và thông báo dùng adapter cá nhân,
  giấy nộp tiền cá nhân báo chưa hỗ trợ trước khi gửi request doanh nghiệp.
- Chẩn đoán EXE nhận loại tài khoản và proxy; nhãn kết nối hiển thị đúng cổng.
- Kiểm tra cập nhật và liên kết tải chuyển từ GitLab sang GitHub Releases;
  bỏ qua bản nháp/thử nghiệm, không tạo link EXE giả khi chưa có asset.

## [2.1.1] — 2026-11-03

- Cập nhật app không bắt tải lại: kho nằm ngoài EXE và database nâng cấp tại chỗ
  (backup + integrity check trước khi ghi), nên hồ sơ và tệp đã tải vẫn dùng được
  sau khi thay bản.
- Tab Tờ khai: cột Thao tác đổi thành **Xem file** và mở XML của hồ sơ bằng ứng
  dụng mặc định của Windows. ZIP gốc được giữ nguyên; XML tách ra nằm cạnh ZIP và
  gắn với hash nội dung ZIP nên lần sau mở lại không giải nén lại.
- Không dùng `extractall`: chặn member tuyệt đối/`..`/ổ đĩa/UNC/symlink, giới hạn
  số member, dung lượng và tỉ lệ nén; ZIP có nhiều XML cùng loại được báo mơ hồ và
  mở thư mục thay vì tự chọn sai tệp.
- Giảm một request `validateIdTkhai` cho mỗi tờ khai: chỉ dò khả năng tải AJAX
  của DVC một lần mỗi lượt chạy; đường form dự phòng vẫn giữ khi cổng không hỗ
  trợ AJAX.
- Cập nhật bảng từ SQLite ngay trong lúc tra cứu/tải bằng nhịp 250ms thay mốc
  100 bản ghi, nên hồ sơ dùng lại và lô cuối vẫn hiện; tiến trình báo
  "Đã tìm thấy N" và "Đang kiểm tra tệp và hoàn tất danh mục…" thay vì N/N.
- Hoàn tất không thay bảng đang xem bằng rows của job: giữ đúng khoảng ngày và
  bộ lọc, giữ trạng thái/lỗi tra cứu kèm liên kết xem lỗi; báo rõ "Tra cứu"
  khác "Đang xem" khi người dùng đổi ngày trước lúc job xong.
- Lỗi SQLite khi đọc kho local được báo thành PARTIAL/ERROR thay vì làm hỏng
  luồng "Hồ sơ trên máy"; thanh trạng thái tự xuống dòng.
- Thêm 16 kiểm thử hồi quy trong `tests/test_lookup_completion.py`.

## [2.1.0] — 2026-11-02

- SQLite inventory bền vững theo account/RecordKey; đổi kỳ và restart giữ hồ sơ cũ.
- Giữ nguyên bộ chọn ngày sau tải; đổi ngày SELECT local, không gửi HTTP.
- Import JSON có owner, backup và quarantine identity mơ hồ; file cũ được giữ nguyên.
- Checkpoint discovery/download, tải bổ sung và kiểm chứng 100→105: 98 reused, 7 tải thiếu.
- Đọc local khi offline, counts kho/kỳ riêng, nhóm ngày chưa xác định và ngày theo account/tab.
- Metrics không lưu URL/secret; pilot live có quota; tải vẫn tuần tự đến khi chứng minh session isolation.
- Hướng dẫn và giới hạn: [LOCAL_DATABASE_GUIDE](docs/LOCAL_DATABASE_GUIDE.md).

- Thêm **Xóa bộ lọc** (`Ctrl+Shift+F`), giữ lựa chọn tải và báo rõ số tệp đã
  chọn đang bị bộ lọc ẩn; tách hàng tìm kiếm/bộ lọc/thao tác ở cửa sổ nhỏ.
- Sửa nguồn XML nhập tay còn giữ danh sách tệp đã chọn trước đó; giải thích
  ngày đảo ngược, nguồn trống và nơi lưu không hợp lệ trước khi chạy tác vụ.
- Giữ kết quả các nhóm đã hoàn thành khi một nhóm tải liên tiếp gặp lỗi thư mục;
  không kết luận "không có hồ sơ" khi tra cứu bị dừng hoặc chưa đầy đủ.
- Sửa lỗi typecheck HTML; thêm CI Windows chạy test Qt cho mỗi PR.
  Tách logic XML/cập nhật và nhãn phản hồi khỏi Qt để bản core chạy test độc
  lập; khai báo dependency `packaging` dùng để so sánh phiên bản cập nhật.
  Chi tiết và ảnh: [review UX](docs/UX_REVIEW_20261022.md).

## [2.0.1] — 2026-10-22

Bản phát hành công khai kế tiếp sau 2.0.0; gộp các bản nội bộ 2.0.1–2.0.4 và bộ UX mới.

- Bổ sung giao diện **Phản hồi CQT** dạng bảng con, **XML Viewer** hai chế độ,
  tab **Thông báo thuế** độc lập, xuất **hồ sơ ZIP** có manifest và màn hình
  **Đối soát/Xuất báo cáo**; giữ nguyên hai module Tờ khai/Phản hồi CQT và
  Thông báo thuế.
- Sửa parse bảng: hàng footer/tổng/không có handler được bỏ qua êm; hàng có
  handler nhưng ID lệch vẫn báo lỗi để không giấu thay đổi schema.
- Nhận đúng ZIP thông báo `04/SS-HĐĐT` (XML `<TBao>`), không còn báo nhầm
  "không phải ZIP"; tờ khai vẫn bắt buộc XML declaration.
- Giảm thời gian chờ HTTP 429 từ 15 giây xuống backoff **2s → 4s → 8s**
  (tôn trọng `Retry-After` nếu cổng gửi); dùng lại trang chi tiết/CSRF giữa
  file chính và thông báo để bớt một request mỗi hồ sơ.
- Giữ lưu mật khẩu trong Windows Credential Manager, retry thông báo, định
  danh tài khoản/hồ sơ và các bản sửa 2.0.4.
- Kiểm thử: **861 tests OK (6 skip)**, ruff/mypy pass; tài khoản thật 4/4
  hồ sơ `04/SS-HĐĐT` và 12/12 thông báo trong 14,23 giây.
- Tự kiểm tra bản mới khi mở app: hiện banner ngay trên cửa sổ kèm nút
  **Tải ngay**/**Để sau**, nháy taskbar nếu app không được focus; không cần bấm
  kiểm tra. Chỉ gọi API công khai GitLab, không gửi thông tin tài khoản thuế.

## [2.0.4] — 2026-10-22

- Tải thông báo DVC khi HTTP 429: cho phép retry riêng thao tác chỉ đọc này,
  chờ Retry-After và thử lại ít nhất 5 lần sau lượt đầu; vẫn chịu timeout,
  budget và hủy an toàn. Không bật retry cho các POST đăng nhập/nghiệp vụ khác.
- Thêm liên kết mở từng thông báo/thư mục ngay trong chi tiết tờ khai; tổng
  kết tách lỗi thông báo khỏi ZIP và chỉ rõ hồ sơ còn thiếu thông báo.

- Rà soát thông báo theo tờ khai: đối chiếu khóa hồ sơ cha/checksum, sửa
  bộ lọc/tìm kiếm, đọc lý do lồng trong XML, giữ trạng thái chưa hiểu là chưa
  xác định; bổ sung sheet tham chiếu thông báo trong báo cáo Excel.
  [Review](docs/NOTICE_REVIEW_20261022.md).

- Tab Tờ khai có cột **Thông báo** đọc trực tiếp XML trong
  `thong-bao-dinh-kem/<mã hồ sơ>/` (tiếp nhận / chấp nhận / không chấp nhận),
  bấm để mở từng tệp; tờ khai bị từ chối được tô đỏ và vào nhóm "Cần kiểm tra".
  Không đọc/ghi mạng, không sửa tệp đã tải.
- Sửa `SCHEMA_CHANGED: REQUIRED_COLUMNS_MISSING_OR_AMBIGUOUS:lan_nop` trên DVC:
  nhận đúng tiêu đề `Lần nộp (Tờ khai)/File số (DLVC)`. Giữ kiểm tra cột bắt buộc,
  cột trùng, thứ tự cột và giá trị lần nộp; không đoán theo vị trí.
- Nhận hàng DVC bỏ ô cuối `Hồ sơ đính kèm` dù vẫn hiện tiêu đề. Chỉ cho phép
  thiếu cột tùy chọn ở cuối hàng; thiếu cột giữa hoặc cột bắt buộc vẫn báo lỗi.
- Smoke Python/EXE thêm bảng DVC tổng hợp với tiêu đề thực tế. Chẩn đoán online
  nhận tùy chọn `dvc` rõ ràng và ghi nguồn hồ sơ để phân biệt DVC với legacy.
- Review các parser còn lại: sửa ETAX bỏ sót bảng khi có nhiều khối cùng CSS,
  ánh xạ thông báo legacy theo tên cột, bỏ text ẩn khi đọc rỗng/phân trang,
  nhận CAPTCHA qua classifier chung và chặn ID GNT xung đột.
  Chi tiết: [SCHEMA_REVIEW_20261022.md](docs/SCHEMA_REVIEW_20261022.md).
- Sửa metadata EXE lấy nhầm phiên bản từ Python đã cài ở checkout cũ; đọc
  phiên bản từ đúng file source, buộc code/metadata/smoke/receipt khớp nhau.
- Nhận phản hồi DVC `status=999` có `desc` xác nhận CAPTCHA sai để thử OCR
  tiếp theo đúng giới hạn; không gán thông điệp lạ hoặc mọi status 999 là CAPTCHA.

## [2.0.3] — 2026-10-21

- Sửa lỗi `NoneType.get` khi trang cổng chứa nhiều phần tử HTML ẩn lồng nhau.
- GNT nhận hai tiêu đề DS chi tiết dài trên cổng thật và dòng tổng tiền theo
  loại tiền ở cuối bảng. Không bỏ qua ô gộp bất thường trong hàng hồ sơ.
- Bấm MST trên thanh đầu để chọn công ty đã lưu; dialog đăng nhập có danh sách
  MST, tự điền mật khẩu và nút quên tài khoản. Chỉ lưu sau đăng nhập thành công
  khi bật “Lưu mật khẩu trên máy này”, bằng Windows Credential Manager; không
  ghi mật khẩu vào settings, log hay file JSON. Đăng xuất xóa phiên hiện tại;
  “Quên tài khoản đã lưu” xóa mật khẩu khỏi Windows Credential Manager.
- Thêm kiểm thử lỗi HTML/GNT và roundtrip kho mật khẩu bằng tài khoản giả vào
  smoke source/EXE. Chẩn đoán online giới hạn hỗ trợ cả tờ khai, GNT, thông báo.

## [2.0.2] — 2026-10-21

- Sửa chặn `DIRECTORY_LEGACY_UNOWNED` sau nâng cấp: desktop tự chọn nhánh
  `tai-moi` của đúng tài khoản khi thư mục cũ chưa có owner manifest. Dữ liệu
  cũ giữ nguyên để mở offline; không tự gán sở hữu hoặc nhận tệp cũ là đã tải.
  Thư mục đã có owner hợp lệ vẫn được dùng lại như trước.
- Thông báo lỗi CLI giải thích đúng giới hạn của công cụ chuyển danh mục.
- Kiểm thử có quyền trên cổng thật phát hiện và sửa alias `Tải thông báo`
  riêng cho bảng tờ khai legacy; chuẩn hóa ngắt dòng trong header thông báo,
  lấy đúng messageId thay vì số tham chiếu hiển thị, nhận namespace XML
  `TBaoThue` riêng. Giữ kiểm tra loại tệp và từ chối namespace chưa hỗ trợ.
- Nhận đúng phản hồi `Mã xác thực không chính xác` để thử lại CAPTCHA hữu hạn;
  không coi chuỗi alert tĩnh hay nội dung XML tờ khai/thông báo là lỗi đăng nhập.
- Chế độ chẩn đoán online opt-in trong EXE dùng Worker/OCR thật, đọc credential
  từ file cấu hình có sẵn; giới hạn ba khoảng ngày 31 ngày, request/thời gian/
  dung lượng, mỗi khoảng tối đa một hồ sơ kèm thông báo. Không chạy khi mở app.

## [2.0.0] — 2026-10-19

- Build local đăng nhập 20/10: nhận diện trang xác minh truy cập HTTP 200;
  không tính lỗi tài khoản/mật khẩu thành 5 lần OCR; bỏ log alert JavaScript
  chưa thực thi; hiển thị đúng nguyên nhân đăng nhập. Giữ phiên bản 2.0.0.
  [Bằng chứng và giới hạn](docs/CAPTCHA_ACCESS_VERIFICATION_20261020.md).
- Build local review 20/10/2026: cập nhật form DSE sau đăng nhập bị từ chối,
  dừng fallback nhập tay bị từ chối thay vì hỏi lặp; dùng đúng form khi cổng đổi
  tên; kiểm tra lại nguồn XML và bắt buộc OCR source/EXE khớp. 476 test/6 skip,
  native UI 18/18 và frozen offline/OCR đạt. Giữ 2.0.0; chưa thay asset công khai.
  [Review và hash bản local](docs/DEEP_REVIEW_20261020.md).
- Cập nhật lại asset 2.0.0: tự thử CAPTCHA tối đa 5 lần với ảnh mới khi phải thử
  lại, sau đó mới thông báo và cho nhập tay. Hiển thị tiến độ OCR; thành công
  đặt lại bộ đếm. Model OCR giữ nguyên như Python. Không tạo phiên bản mới.
- Giao diện mới: chọn kỳ nhanh, lọc và chọn nhiều hồ sơ, khung chi tiết,
  lịch sử tải, xuất danh sách Excel; có ảnh UI mới và hướng dẫn ngắn trong README.
- Tách trạng thái thuế/trạng thái tệp; kiểm tra tệp đã có, tải phần chưa có hoặc
  thử lại lỗi. Tra cứu không tạo dữ liệu đầu ra; chỉ tải đúng hồ sơ đã chọn.
- Sửa trang chuyển tiếp/redirect/form legacy cho GNT và thông báo; giới hạn
  đăng nhập lại một lần, báo lỗi HTTP rõ thay vì lặp tra cứu rỗng.
- Sửa xử lý quyền ghi/OneDrive/tệp khóa/hết đĩa, giữ tệp đã tải xong.
- DVC mặc định bật; ETAX dùng chung phiên, DVC tách cookie; offline không mạng.
- Full EXE 88,323,106 B, OCR tự động; 467 test tổng/6 skip, native UI 18/18,
  frozen offline/OCR hai lượt PASS. [Nghiệm thu](docs/DESKTOP_ACCEPTANCE.md).

## [1.1.0] — 2026-10-19

- Desktop bật DVC mặc định; CLI giữ mặc định cũ. DVC lỗi không làm mất kết quả
  ETAX khi tra cứu qua cutoff. Cookie hai cổng tách biệt.
- Giao diện thêm màu theo thao tác, hướng dẫn khi trống, footer lỗi ngắn có
  liên kết nhật ký; giữ bảng luôn hiện ở màn hình thấp. Ngày mặc định là tháng trước.
- Thêm thông tin phiên bản/build, ghi chú thay đổi và kiểm tra GitLab public
  releases theo nút bấm. Không tự tải/cài và không gửi thông tin thuế.
- Retry hữu hạn lỗi khóa tệp Windows 5/32/33; báo hướng khắc phục lỗi ghi danh
  mục, giữ kết quả/tệp đã tải. Mặc định tránh Documents chuyển vào OneDrive.
- CAPTCHA OCR bị từ chối chuyển sang nhập tay; hiển thị `Đã có hợp lệ` khi reuse.
- Thêm tải nhiều nhóm tuần tự, mở/chuyển dữ liệu cũ không cần đăng nhập.
- Build từ venv runtime mới, tách công cụ kiểm tra; thêm qjpeg cho CAPTCHA JPEG,
  metadata phiên bản 1.1.0.0, ma trận UI đủ 15 cấu hình.
- Kiểm thử dữ liệu thật: tải 5 hồ sơ DVC, 52 GNT và 5 thông báo; chạy lại giữ
  hash; khoảng thông báo 01/06–01/07/2025 trả 2 bản ghi. Không đưa hồ sơ thật vào EXE.
- Số đo cuối, hash, kiểm thử và giới hạn: [nghiệm thu](docs/DESKTOP_ACCEPTANCE.md),
  [dung lượng](docs/BUILD_SIZE_REPORT.md).

## [1.0.0] — 2026-10-19

Bản desktop compact, một tài khoản/một phiên ETAX và Full EXE nhẹ hơn. Số
version trong EXE vẫn là 1.0.0; đây là bản phát hành desktop của mốc này.

### Thêm

- `desktop` (PySide6): bốn nghiệp vụ Tờ khai, Giấy nộp tiền, Thông báo thuế và
  Phân tích XML, gọi pipeline Python in-process thay vì spawn CLI.
- `ETaxSessionManager` dùng chung `requests.Session` + DSE/home state cho ba
  nghiệp vụ ETAX legacy; DVC có client/cookie riêng; Offline không tạo client.
- Một dialog tài khoản ở header; mật khẩu masked, chỉ tồn tại trong bộ nhớ,
  không lưu vào settings/log/argv.
- RunHooks tùy chọn cho tiến độ/cancellation; `Dừng an toàn` không kill thread.
- Dialog CAPTCHA thủ công hoạt động ở bản `--windowed`, không dùng stdin.
- Settings/log có redaction; output mặc định theo Known Folder, chọn được thư mục.
- Màn hình compact: ngày/nơi lưu dùng chung, state riêng từng tab, footer một
  hàng, empty state, bảng cuộn nội bộ; hỗ trợ 1024×600 và DPI 100–150%.

### Sửa

- Không còn đăng nhập lại khi chuyển tab hoặc chạy lần lượt Tờ khai → GNT →
  Thông báo; test xác minh login chỉ một lần và 0 login khi đổi tab.
- Phiên hết hạn được invalidate và relogin tối đa một lần, không loop; đổi tài
  khoản xóa cookie/state cũ.
- Không báo `Thành công` cho kết quả rỗng, lỗi, DVC bị tắt hoặc báo cáo chưa tạo;
  cutoff DVC trả `PARTIAL`/thiếu dữ liệu đúng nghĩa.
- Test UI kiểm tra control thực sự hiển thị (tab hoặc combo) thay vì widget ẩn.

### Đóng gói

- Full EXE onefile/windowed: **202.938.102 → 88.136.033 byte** (−56,6%),
  OneDir **410.887.557 → 223.147.429 byte** (−45,7%), vẫn có OCR tự động.
- Chỉ đóng gói model mặc định `ddddocr/common_old.onnx`; loại model beta và
  detection không được desktop dùng.
- Loại FFmpeg video backend, `PIL._avif/_webp`, opengl32sw, Qt
  Quick/Qml/Pdf/OpenGL/Network/SVG/VirtualKeyboard, translations và plugin
  không dùng; giữ `qwindows.dll`, Qt core/GUI/Widgets, cv2, ONNX CPU, numpy.
- `requirements-desktop.txt` chuyển sang pin runtime CPython 3.11, bỏ `-e .[dev]`;
  spec có chế độ onedir để đo nội tạng, audit archive và frozen smoke tự động.
- SHA-256 bản bàn giao:
  `605d94dabdd755ebbb9c3e6ef215019c2a6fe91bda0148ebd5b1ee08d77e906d`.

### Kiểm thử

- 421 test pass, 6 skip (OCR tùy chọn); ruff pass; mypy `gdt_tax` pass.
- Frozen self-test hai lượt trong thư mục Unicode chỉ có EXE: offline + mapping +
  OCR, socket bị chặn; GUI native và 10 cấu hình UI/DPI pass.
- Audit: 158 archive entry, 0 đường dẫn cấm, 0 secret khớp, 1 model ONNX.

### Giới hạn

- Chưa kiểm chứng trên VM Windows sạch, tài khoản thuế thật, DVC live, RDP hoặc
  đổi màn hình/DPI vật lý.
- Bản Full không kèm model beta của ddddocr; cần beta thì chạy từ source.
- Chưa build bản Lite (CAPTCHA nhập tay), chưa thử UPX, EXE chưa ký số.
