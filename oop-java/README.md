# Lập trình hướng đối tượng với Java · PTIT

Kho mã phục vụ học tập và ôn luyện môn Lập trình hướng đối tượng tại Học viện Công nghệ Bưu chính Viễn thông (PTIT). Bạn có thể tra cứu **258 mã bài CODE PTIT** theo **7 chủ đề** hoặc luyện tập với **42 bài thực hành** có đề bài, ví dụ và lời giải.

[Chạy bài đầu tiên](#chạy-bài-đầu-tiên) · [Tra cứu theo chủ đề](#tra-cứu-theo-chủ-đề) · [Đề thực hành](#đề-thực-hành) · [Chạy bằng Maven](#chạy-bằng-maven) · [Chạy bằng IntelliJ IDEA](#chạy-bằng-intellij-idea)

## Chạy bài đầu tiên

Dự án sử dụng **JDK 25** và **UTF-8** theo [cấu hình Maven](Basic/pom.xml). Sau khi cài JDK và Git, mở terminal để tải mã nguồn.

```shell
git clone https://github.com/hoanganh1601/PTIT-Code-Archive.git
cd PTIT-Code-Archive/oop-java
```

Các lệnh dưới đây đều chạy từ thư mục `PTIT-Code-Archive/oop-java`. Hãy thử bài [J04001 – Khai báo lớp Point](Basic/src/main/java/ptit/code/khai_bao_lop_va_doi_tuong/j04001/) trực tiếp bằng JDK. Bạn có thể thử ngay trong PowerShell, Bash hoặc Zsh mà chưa cần cài Maven.

```shell
echo "1 0 0 3 4" | java Basic/src/main/java/ptit/code/khai_bao_lop_va_doi_tuong/j04001/Main.java
```

Số `1` là số bộ kiểm thử. Bốn số tiếp theo là tọa độ hai điểm `(0, 0)` và `(3, 4)`. Chương trình in khoảng cách giữa hai điểm với bốn chữ số sau dấu thập phân.

```text
5.0000
```

[Main.java](Basic/src/main/java/ptit/code/khai_bao_lop_va_doi_tuong/j04001/Main.java) đọc tọa độ và tạo hai đối tượng. [Point.java](Basic/src/main/java/ptit/code/khai_bao_lop_va_doi_tuong/j04001/Point.java) định nghĩa phương thức `distance` để tính khoảng cách.

## Tra cứu theo chủ đề

Trong [`ptit/code`](Basic/src/main/java/ptit/code/), tên thư mục của mỗi bài là mã viết thường. Nếu đã biết mã, bạn có thể tìm theo đường dẫn như `j04001/Main.java`. Với bài có nhiều lớp, mở cả thư mục để xem các lớp liên quan.

| Chủ đề | Số mã | Bài tiêu biểu |
| --- | ---: | --- |
| [Lập trình Java cơ bản](Basic/src/main/java/ptit/code/lap_trinh_java_co_ban/) | 29 | [J01004 – Số nguyên tố](Basic/src/main/java/ptit/code/lap_trinh_java_co_ban/j01004/) |
| [Xâu ký tự](Basic/src/main/java/ptit/code/string/) | 38 | [J03004 – Chuẩn hóa xâu họ tên - 1](Basic/src/main/java/ptit/code/string/j03004/) |
| [Khai báo lớp và đối tượng](Basic/src/main/java/ptit/code/khai_bao_lop_va_doi_tuong/) | 24 | [J04001 – Khai báo lớp Point](Basic/src/main/java/ptit/code/khai_bao_lop_va_doi_tuong/j04001/) |
| [Mảng đối tượng](Basic/src/main/java/ptit/code/mang_doi_tuong/) | 81 | [J05007 – Sắp xếp danh sách đối tượng nhân viên](Basic/src/main/java/ptit/code/mang_doi_tuong/j05007/) |
| [Quan hệ giữa các lớp](Basic/src/main/java/ptit/code/class_relationships/) | 9 | [J06001 – Tính toán hóa đơn bán quần áo](Basic/src/main/java/ptit/code/class_relationships/j06001/) |
| [Vào ra file](Basic/src/main/java/ptit/code/vao_ra_file/) | 60 | [J07002 – Tính tổng](Basic/src/main/java/ptit/code/vao_ra_file/j07002/) |
| [Java Collections](Basic/src/main/java/ptit/code/collection/) | 17 | [J08020 – Kiểm tra dãy ngoặc đúng](Basic/src/main/java/ptit/code/collection/j08020/) |

Số mã được tính theo thư mục. Riêng [HELLOJAR – Học phí](#chạy-riêng-hellojar) cần thư viện đi kèm đề bài. Kết quả biên dịch không xác nhận trạng thái chấm bài trên CODE PTIT.

## Đề thực hành

Mở các file trong [`docs/thuc-hanh`](docs/thuc-hanh/) bằng trình duyệt sau khi tải kho về máy. Dùng [danh mục bài trên lớp](docs/classroom-index.md) để đối chiếu số bài trong đề với package tương ứng trong [`ptit/classroom`](Basic/src/main/java/ptit/classroom/).

| Bộ đề | Tài liệu | Số bài | Nội dung tiêu biểu |
| --- | --- | ---: | --- |
| 1 | [Phần 1](docs/thuc-hanh/de1.1.html) · [Phần 2](docs/thuc-hanh/de1.2.html) · [Phần 3](docs/thuc-hanh/de1.3.html) | 14 | Xử lý văn bản, xếp hạng sinh viên, quản lý đồ án |
| 2 | [Đề 2](docs/thuc-hanh/de2.html) | 15 | File nhị phân, ma trận, quan hệ giữa các lớp |
| 3 | [Đề 3](docs/thuc-hanh/de3.html) | 13 | Số nguyên lớn, quản lý tuyến xe buýt, lập lịch thi |

## Chạy bằng Maven

Để biên dịch các bài bằng Maven, mở terminal tại thư mục chứa `README.md` và chạy hai lệnh sau. Maven bỏ qua riêng `HELLOJAR` vì kho mã không kèm thư viện của bài này.

```shell
mvn -version
mvn -f Basic/pom.xml compile
```

Nếu terminal không nhận lệnh `mvn`, thêm thư mục `bin` của Maven vào `PATH` hoặc [chạy bằng IntelliJ IDEA](#chạy-bằng-intellij-idea). Nếu `mvn -version` hiển thị phiên bản Java khác 25, kiểm tra xem `JAVA_HOME` đã trỏ đến JDK 25 chưa.

Maven đặt các lớp đã biên dịch trong `Basic/target/classes`. Khi chạy một bài, dùng tên đầy đủ của lớp `Main`, gồm cả phần `package` ở đầu file Java.

```shell
echo "1 0 0 3 4" | java -cp Basic/target/classes ptit.code.khai_bao_lop_va_doi_tuong.j04001.Main
```

### Bài đọc dữ liệu từ file

Các file dữ liệu thử nghiệm như `.in` và `.DAT` được [loại khỏi Git](.gitignore). Hãy kiểm tra tên file, kiểu dữ liệu và thư mục làm việc trước khi chạy.

Ví dụ, [J07002 – Tính tổng](Basic/src/main/java/ptit/code/vao_ra_file/j07002/Main.java) đọc file văn bản `DATA.in`. Đặt file này cạnh `README.md` với nội dung mẫu bên dưới. Nếu đã có dữ liệu riêng, hãy sao lưu trước khi thay nội dung.

```text
12 PTIT 7 -4 2147483648
```

Sau khi biên dịch bằng Maven, chạy lệnh sau từ cùng thư mục.

```shell
java -cp Basic/target/classes ptit.code.vao_ra_file.j07002.Main
```

Kết quả là **`15`**, bằng `12 + 7 - 4`. Chương trình bỏ qua `PTIT` vì đây là chuỗi ký tự và `2147483648` vì giá trị này vượt giới hạn của kiểu `int`.

### Chạy riêng HELLOJAR

[Mã nguồn HELLOJAR](Basic/src/main/java/ptit/code/lap_trinh_java_co_ban/hellojar/Main.java) sử dụng `view.InvoiceView` và các lớp thuộc `vn.edu.ptit`. Khi có thư viện của đề, thay `duong-dan/thu-vien.jar` bằng đường dẫn tới file JAR và chạy từ thư mục `oop-java` bằng JDK 25.

```shell
java -cp "duong-dan/thu-vien.jar" Basic/src/main/java/ptit/code/lap_trinh_java_co_ban/hellojar/Main.java
```

## Chạy bằng IntelliJ IDEA

1. Chọn **File → Open**, mở [`Basic/pom.xml`](Basic/pom.xml) dưới dạng dự án Maven và chờ đồng bộ.
2. Đặt **Project SDK** thành **JDK 25** trong **File → Project Structure**.
3. Mở `Main.java` của bài cần chạy và chọn **Run** cạnh phương thức `main`. Nếu bài đọc từ `System.in`, nhập dữ liệu trong cửa sổ **Run**.
4. Nếu gặp `FileNotFoundException`, mở **Run → Edit Configurations**, đặt **Working directory** trỏ đến thư mục chứa dữ liệu rồi chạy lại.

## Thêm bài mới

- **Bài CODE PTIT** – Tạo thư mục `Basic/src/main/java/ptit/code/<chu_de>/<ma_bai>` với mã bài viết thường. Đặt `Main.java` và các lớp hỗ trợ trong cùng package, rồi cập nhật [danh mục CODE PTIT](docs/problem-index.md).
- **Bài trên lớp** – Đặt bài trong nhóm thực hành tương ứng dưới `ptit/classroom` và bổ sung đường dẫn vào [danh mục](docs/classroom-index.md).
- **Trước khi nộp bài** – Chạy lại ví dụ trong đề, kiểm tra định dạng đầu ra và chuẩn bị bản nộp theo yêu cầu về tên lớp, khai báo `package` và cách đọc dữ liệu.
