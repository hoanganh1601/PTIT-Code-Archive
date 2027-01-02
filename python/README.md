# Python PTIT

**299 lời giải Python** cho các bài tập trên [Code PTIT](https://code.ptit.edu.vn/). Mỗi mã bài có một tệp `.py` riêng. Chọn mã trong [danh mục](#danh-mục-bài-tập) để mở mã nguồn.

[Thực hành](#thực-hành) · [Theo chủ đề](#chọn-bài-theo-chủ-đề) · [Chạy thử](#chạy-thử) · [Bài đọc tệp](#các-bài-đọc-tệp) · [Góp ý](#góp-ý)

## Tra cứu nhanh

Nhấn **Ctrl + F** (macOS dùng **⌘ + F**) để tìm theo mã hoặc tên đề. Nếu bạn biết số thứ tự trên Code PTIT, chọn nhóm mã tương ứng bên dưới.

| STT | Nhóm mã | STT | Nhóm mã |
| ---: | :--- | ---: | :--- |
| 1–18 | [ICPC](#icpc) | 186–206 | [PY04](#py04) |
| 19–20 | [PY00](#py00) | 207–249 | [PYKT0](#pykt0) |
| 21–97 | [PY01](#py01) | 250–286 | [PYKT1](#pykt1) |
| 98–173 | [PY02](#py02) | 287–297 | [PYKT2](#pykt2) |
| 174–185 | [PY03](#py03) | 298–299 | [TH](#th) |

## Thực hành

Ba buổi gồm **27 bài**. Mỗi trang HTML có đề bài, dữ liệu mẫu, kết quả và mã Python. Nội dung được biên soạn lại từ mã nguồn và các mẫu đã lưu nên có thể khác đề gốc.

| Buổi | Nội dung | Số bài | Mã nguồn | Tài liệu |
| :--- | :--- | ---: | :--- | :--- |
| 1 | Lập trình cơ bản | 10 | [Thuchanh1](Thuchanh1/) | [thuchanh1.html](docs/thuc-hanh/thuchanh1.html) |
| 2 | Cấu trúc dữ liệu và thuật toán | 10 + 1 bổ sung | [Thuchanh2](Thuchanh2/) | [thuchanh2.html](docs/thuc-hanh/thuchanh2.html) |
| 3 | Toán học và tối ưu | 6 | [Thuchanh3](Thuchanh3/) | [thuchanh3.html](docs/thuc-hanh/thuchanh3.html) |

**Xem trên trình duyệt.** [Tải bản ZIP](https://github.com/hoanganh1601/PTIT-Code-Archive/archive/refs/heads/main.zip), giải nén rồi mở `python/docs/thuc-hanh/thuchanh1.html`. Giữ ba tệp HTML trong cùng thư mục để chuyển buổi, tìm bài, sao chép ví dụ và in đề.

**Lưu ý cho buổi 2.** Bài 9 về đếm hình chữ nhật nằm ở mục `#Ex-9` trong [Ex-0.py](Thuchanh2/Ex-0.py). Tệp [Ex-9.py](Thuchanh2/Ex-9.py) giải bài bổ sung về hộp không nắp. [Ex-8.py](Thuchanh2/Ex-8.py) và [bai6.py](Thuchanh2/bai6.py) cùng giải bài ngôi sao ma thuật.

## Chọn bài theo chủ đề

| Thư mục | Số bài | Bài gợi ý | Kỹ thuật |
| :--- | ---: | :--- | :--- |
| [Biến và kiểu dữ liệu cơ bản](Variable%20and%20Basic%20Data%20Types/) | 82 | [Tháp Hà Nội](Variable%20and%20Basic%20Data%20Types/PY01046.py) | Đệ quy |
| [Câu lệnh điều kiện](Conditional_Statements/) | 6 | [Đếm cặp đồng xu](Conditional_Statements/PY02038.py) | Đếm theo hàng và cột |
| [Danh sách và ma trận](List/) | 131 | [Đoạn liên tiếp nhỏ hơn](List/PY02050.py) | Ngăn xếp đơn điệu |
| [Từ điển và đồ thị](Dictionary/) | 27 | [Đồ thị hình sao](Dictionary/PY03008.py) | Đếm bậc của đỉnh |
| [Lập trình hướng đối tượng](OOP/) | 32 | [Lập hóa đơn – 1](OOP/PY04015.py) | Xây dựng lớp và sắp xếp đối tượng |
| [ICPC và thực hành](ICPC/) | 21 | [Thu gọn dãy số](ICPC/ICPC0101.py) | Ngăn xếp |

## Chạy thử

Cài Python 3 và Git, sau đó chạy các lệnh sau trong terminal để thử bài [PY02005 – Cặp nghịch thế](List/PY02005.py).

```sh
git clone https://github.com/hoanganh1601/PTIT-Code-Archive.git
cd PTIT-Code-Archive/python
python List/PY02005.py
```

Nếu máy dùng lệnh `python3` hoặc `py`, hãy thay `python` bằng lệnh tương ứng. Với đường dẫn có khoảng trắng, đặt đường dẫn trong dấu ngoặc kép, chẳng hạn `python "Variable and Basic Data Types/PY01046.py"`.

**Dữ liệu vào** gồm số phần tử ở dòng đầu và dãy số ở dòng tiếp theo. Dán hai dòng sau vào terminal rồi nhấn Enter.

```text
5
2 4 1 3 5
```

**Kết quả**

```text
3
```

Ba cặp nghịch thế là `(2, 1)`, `(4, 1)` và `(4, 3)`. Trong mỗi cặp, số đứng trước lớn hơn số đứng sau.

### Các bài đọc tệp

Đặt tệp dữ liệu vào **thư mục đang chạy lệnh**. Ví dụ, nếu chạy `python List/PYKT090.py` từ thư mục `PTIT-Code-Archive/python`, hãy đặt `CONTACT.in` cạnh `README.md` trong thư mục này.

| Mã bài | Tệp đầu vào | Ghi chú |
| :--- | :--- | :--- |
| [PYKT069](List/PYKT069.py) | `CATHI.in` | Danh sách ca thi |
| [PYKT070](List/PYKT070.py) | `MONTHI.in`, `CATHI.in`, `LICHTHI.in` | Cần đủ ba tệp |
| [PYKT071](List/PYKT071.py) | `DATA1.in`, `DATA2.in` | Hai tệp nhị phân |
| [PYKT075](List/PYKT075.py) | `SOTAY.txt` | Ghi kết quả vào `DIENTHOAI.txt` |
| [PYKT086](List/PYKT086.py) | `DATA.in` | Chuyển đổi nhị phân |
| [PYKT090](List/PYKT090.py) | `CONTACT.in` | Mỗi dòng một địa chỉ email |
| [PYKT091](List/PYKT091.py) | `VANBAN.in` | Tìm từ thuận nghịch dài nhất |
| [PYKT098](Dictionary/PYKT098.py) | `DATA.in` | Loại bỏ số nguyên |
| [PYKT099](List/PYKT099.py) | `DATA1.in`, `DATA2.in` | Hai tệp văn bản |

Riêng [PYKT13012 – Tổng Fibonacci](List/PYKT13012.py) có thể dùng NumPy để tăng tốc. Nếu máy chưa cài NumPy, chương trình tự dùng phiên bản viết bằng Python thuần.

## Danh mục bài tập

Các bài được xếp theo số thứ tự trên Code PTIT. Dấu **—** ở cột **Độ khó** cho biết đề chưa có mức phân loại.

### ICPC

| STT | Mã bài | Tên đề | Độ khó |
| ---: | :--- | :--- | :--- |
| 1 | [ICPC0058](ICPC/ICPC0058.py) | Đỉnh thắt | Trung bình |
| 2 | [ICPC0100](ICPC/ICPC0100.py) | Dãy số đẹp | Nâng cao |
| 3 | [ICPC0101](ICPC/ICPC0101.py) | Thu gọn dãy số | Cơ bản |
| 4 | [ICPC0104](ICPC/ICPC0104.py) | Tìm số nhỏ nhất | Cơ bản |
| 5 | [ICPC0105](ICPC/ICPC0105.py) | Tìm số lớn nhất | Cơ bản |
| 6 | [ICPC0106](ICPC/ICPC0106.py) | Đổi cơ số – 2 | Cơ bản |
| 7 | [ICPC0107](ICPC/ICPC0107.py) | Thay đổi chữ số | Cơ bản |
| 8 | [ICPC0108](ICPC/ICPC0108.py) | Sum Triple Zero | Cơ bản |
| 9 | [ICPC0109](ICPC/ICPC0109.py) | Min Triple | Cơ bản |
| 10 | [ICPC0110](ICPC/ICPC0110.py) | Max Triple | Cơ bản |
| 11 | [ICPC0111](ICPC/ICPC0111.py) | Xoay mảng | Cơ bản |
| 12 | [ICPC0112](ICPC/ICPC0112.py) | Prime – Triplet | Cơ bản |
| 13 | [ICPC0113](ICPC/ICPC0113.py) | Emirp Number | Cơ bản |
| 14 | [ICPC0114](ICPC/ICPC0114.py) | Perfect Prime | Cơ bản |
| 15 | [ICPC0115](ICPC/ICPC0115.py) | Số Krish | Cơ bản |
| 16 | [ICPC0116](ICPC/ICPC0116.py) | Con số duyên nợ | Cơ bản |
| 17 | [ICPC0117](ICPC/ICPC0117.py) | Chúc mừng năm mới | Cơ bản |
| 18 | [ICPC0118](ICPC/ICPC0118.py) | Cung hoàng đạo | Cơ bản |

[↑ Tra cứu nhanh](#tra-cứu-nhanh)

### PY00

| STT | Mã bài | Tên đề | Độ khó |
| ---: | :--- | :--- | :--- |
| 19 | [PY00000](Variable%20and%20Basic%20Data%20Types/PY00000.py) | Welcome to Python | Cơ bản |
| 20 | [PY0005](ICPC/PY0005.py) | Bài tập 5 | — |

[↑ Tra cứu nhanh](#tra-cứu-nhanh)

### PY01

| STT | Mã bài | Tên đề | Độ khó |
| ---: | :--- | :--- | :--- |
| 21 | [PY01000](Variable%20and%20Basic%20Data%20Types/PY01000.py) | Hello | Cơ bản |
| 22 | [PY01001](Variable%20and%20Basic%20Data%20Types/PY01001.py) | Kiểm tra chẵn lẻ | Cơ bản |
| 23 | [PY01002](Variable%20and%20Basic%20Data%20Types/PY01002.py) | Phép cộng | Cơ bản |
| 24 | [PY01003](Variable%20and%20Basic%20Data%20Types/PY01003.py) | Làm tròn số | Cơ bản |
| 25 | [PY01004](Variable%20and%20Basic%20Data%20Types/PY01004.py) | Nguyên tố | Cơ bản |
| 26 | [PY01005](Variable%20and%20Basic%20Data%20Types/PY01005.py) | Số may mắn | Cơ bản |
| 27 | [PY01006](Variable%20and%20Basic%20Data%20Types/PY01006.py) | Số may mắn – 2 | Cơ bản |
| 28 | [PY01007](Variable%20and%20Basic%20Data%20Types/PY01007.py) | Lãi suất ngân hàng | Cơ bản |
| 29 | [PY01008](Variable%20and%20Basic%20Data%20Types/PY01008.py) | Chuyển thành chữ hoa | Cơ bản |
| 30 | [PY01009](Variable%20and%20Basic%20Data%20Types/PY01009.py) | Chữ hoa – chữ thường | Cơ bản |
| 31 | [PY01010](Variable%20and%20Basic%20Data%20Types/PY01010.py) | Đầu cuối | Cơ bản |
| 32 | [PY01011](Variable%20and%20Basic%20Data%20Types/PY01011.py) | Liệt kê số đẹp | Cơ bản |
| 33 | [PY01012](Variable%20and%20Basic%20Data%20Types/PY01012.py) | Chèn xâu | Cơ bản |
| 34 | [PY01013](Variable%20and%20Basic%20Data%20Types/PY01013.py) | Ước số chung nguyên tố | Cơ bản |
| 35 | [PY01014](Variable%20and%20Basic%20Data%20Types/PY01014.py) | Chia hết cho K | Cơ bản |
| 36 | [PY01015](Variable%20and%20Basic%20Data%20Types/PY01015.py) | Số không giảm | Cơ bản |
| 37 | [PY01016](Variable%20and%20Basic%20Data%20Types/PY01016.py) | Giải mã | Cơ bản |
| 38 | [PY01017](Variable%20and%20Basic%20Data%20Types/PY01017.py) | Mã hóa 1 | Cơ bản |
| 39 | [PY01018](Variable%20and%20Basic%20Data%20Types/PY01018.py) | Mã hóa 2 | Cơ bản |
| 40 | [PY01019](Variable%20and%20Basic%20Data%20Types/PY01019.py) | Khoảng cách ký tự | Cơ bản |
| 41 | [PY01020](Variable%20and%20Basic%20Data%20Types/PY01020.py) | Số phát lộc | Cơ bản |
| 42 | [PY01021](Variable%20and%20Basic%20Data%20Types/PY01021.py) | Tính tổng các chữ số | Cơ bản |
| 43 | [PY01022](Variable%20and%20Basic%20Data%20Types/PY01022.py) | Tổng chữ số | Cơ bản |
| 44 | [PY01023](Variable%20and%20Basic%20Data%20Types/PY01023.py) | Phân tích thừa số nguyên tố | Cơ bản |
| 45 | [PY01024](Variable%20and%20Basic%20Data%20Types/PY01024.py) | Chẵn – lẻ | Cơ bản |
| 46 | [PY01025](Variable%20and%20Basic%20Data%20Types/PY01025.py) | Chèn dấu phẩy | Cơ bản |
| 47 | [PY01026](Variable%20and%20Basic%20Data%20Types/PY01026.py) | Sắp đặt lại xâu ký tự | Trung bình |
| 48 | [PY01027](Variable%20and%20Basic%20Data%20Types/PY01027.py) | Số lộc phát đẹp | Cơ bản |
| 49 | [PY01028](Variable%20and%20Basic%20Data%20Types/PY01028.py) | Tách từ | Cơ bản |
| 50 | [PY01029](Variable%20and%20Basic%20Data%20Types/PY01029.py) | Số đảo nguyên tố cùng nhau | Cơ bản |
| 51 | [PY01030](Variable%20and%20Basic%20Data%20Types/PY01030.py) | Nguyên tố cùng nhau | Cơ bản |
| 52 | [PY01031](Variable%20and%20Basic%20Data%20Types/PY01031.py) | Đổi cơ số | Trung bình |
| 53 | [PY01032](Variable%20and%20Basic%20Data%20Types/PY01032.py) | Số thuận nghịch | Trung bình |
| 54 | [PY01033](Variable%20and%20Basic%20Data%20Types/PY01033.py) | Bộ ba nguyên tố cùng nhau | Cơ bản |
| 55 | [PY01034](Variable%20and%20Basic%20Data%20Types/PY01034.py) | Đổi chỗ các chữ số | Trung bình |
| 56 | [PY01035](Variable%20and%20Basic%20Data%20Types/PY01035.py) | Hệ cơ số 8 | Cơ bản |
| 57 | [PY01036](Variable%20and%20Basic%20Data%20Types/PY01036.py) | Tính tổng phân thức | Cơ bản |
| 58 | [PY01037](Variable%20and%20Basic%20Data%20Types/PY01037.py) | Số phản nguyên tố nhỏ nhất | Cơ bản |
| 59 | [PY01038](Variable%20and%20Basic%20Data%20Types/PY01038.py) | Kiểm tra chia hết cho 7 | Cơ bản |
| 60 | [PY01039](Variable%20and%20Basic%20Data%20Types/PY01039.py) | Kiểm tra số đẹp | Cơ bản |
| 61 | [PY01040](Variable%20and%20Basic%20Data%20Types/PY01040.py) | Mã hóa 3 | Nâng cao |
| 62 | [PY01041](Variable%20and%20Basic%20Data%20Types/PY01041.py) | Số tăng giảm | Cơ bản |
| 63 | [PY01042](Variable%20and%20Basic%20Data%20Types/PY01042.py) | Kiểm tra hệ cơ số 3 | Cơ bản |
| 64 | [PY01043](Variable%20and%20Basic%20Data%20Types/PY01043.py) | Số thuận nghịch chẵn | Cơ bản |
| 65 | [PY01044](Variable%20and%20Basic%20Data%20Types/PY01044.py) | Xử lý xâu ký tự | Cơ bản |
| 66 | [PY01045](Variable%20and%20Basic%20Data%20Types/PY01045.py) | Xâu palindrome | Cơ bản |
| 67 | [PY01046](Variable%20and%20Basic%20Data%20Types/PY01046.py) | Tháp Hà Nội | Trung bình |
| 68 | [PY01047](Variable%20and%20Basic%20Data%20Types/PY01047.py) | Kiểm tra nguyên tố | Cơ bản |
| 69 | [PY01048](Conditional_Statements/PY01048.py) | Tổng liên tiếp | Nâng cao |
| 70 | [PY01049](Variable%20and%20Basic%20Data%20Types/PY01049.py) | Chữ số nguyên tố | Cơ bản |
| 71 | [PY01050](Variable%20and%20Basic%20Data%20Types/PY01050.py) | Ký tự A – B – C | Trung bình |
| 72 | [PY01051](Variable%20and%20Basic%20Data%20Types/PY01051.py) | Tổng chữ số thuận nghịch | Cơ bản |
| 73 | [PY01052](Variable%20and%20Basic%20Data%20Types/PY01052.py) | Tổng chữ số nguyên tố | Cơ bản |
| 74 | [PY01053](Variable%20and%20Basic%20Data%20Types/PY01053.py) | Số chia hết cho 3 | Cơ bản |
| 75 | [PY01054](Variable%20and%20Basic%20Data%20Types/PY01054.py) | Tích chữ số | Cơ bản |
| 76 | [PY01055](Variable%20and%20Basic%20Data%20Types/PY01055.py) | Số xen kẽ | Cơ bản |
| 77 | [PY01056](Variable%20and%20Basic%20Data%20Types/PY01056.py) | Chẵn – lẻ – nguyên tố | Cơ bản |
| 78 | [PY01057](Variable%20and%20Basic%20Data%20Types/PY01057.py) | Vị trí nguyên tố | Cơ bản |
| 79 | [PY01058](Variable%20and%20Basic%20Data%20Types/PY01058.py) | Đoạn cuối nguyên tố | Cơ bản |
| 80 | [PY01059](Variable%20and%20Basic%20Data%20Types/PY01059.py) | Tổng chữ số – tích chữ số | Cơ bản |
| 81 | [PY01060](Variable%20and%20Basic%20Data%20Types/PY01060.py) | Tích chữ số – tổng chữ số | Cơ bản |
| 82 | [PY01061](Variable%20and%20Basic%20Data%20Types/PY01061.py) | Đầu cuối nguyên tố | Cơ bản |
| 83 | [PY01062](Variable%20and%20Basic%20Data%20Types/PY01062.py) | Ưu thế nguyên tố | Cơ bản |
| 84 | [PY01063](Variable%20and%20Basic%20Data%20Types/PY01063.py) | Đếm số trong xâu | Trung bình |
| 85 | [PY01064](Variable%20and%20Basic%20Data%20Types/PY01064.py) | Ký tự thứ K | Trung bình |
| 86 | [PY01065](Conditional_Statements/PY01065.py) | Phép toán cơ bản | Trung bình |
| 87 | [PY01066](Variable%20and%20Basic%20Data%20Types/PY01066.py) | Xâu “thăng bằng” | Trung bình |
| 88 | [PY01067](Variable%20and%20Basic%20Data%20Types/PY01067.py) | Số 2 ưu thế | Trung bình |
| 89 | [PY01068](Variable%20and%20Basic%20Data%20Types/PY01068.py) | Đặt tên | Trung bình |
| 90 | [PY01069](Variable%20and%20Basic%20Data%20Types/PY01069.py) | Chữ số nguyên tố | Trung bình |
| 91 | [PY01070](Conditional_Statements/PY01070.py) | Bài toán hình học – 1 | Trung bình |
| 92 | [PY01071](Variable%20and%20Basic%20Data%20Types/PY01071.py) | Python file | Cơ bản |
| 93 | [PY01072](Variable%20and%20Basic%20Data%20Types/PY01072.py) | Bài toán tổ hợp | Trung bình |
| 94 | [PY01073](Variable%20and%20Basic%20Data%20Types/PY01073.py) | Hoán vị ký tự | Trung bình |
| 95 | [PY01074](Variable%20and%20Basic%20Data%20Types/PY01074.py) | Tổng ước số | Cơ bản |
| 96 | [PY01075](Variable%20and%20Basic%20Data%20Types/PY01075.py) | Trò chơi trên đường thẳng | Cơ bản |
| 97 | [PY01076](Variable%20and%20Basic%20Data%20Types/PY01076.py) | Số nguyên lớn | Cơ bản |

[↑ Tra cứu nhanh](#tra-cứu-nhanh)

### PY02

| STT | Mã bài | Tên đề | Độ khó |
| ---: | :--- | :--- | :--- |
| 98 | [PY02002](List/PY02002.py) | Liệt kê số Fibonacci | Cơ bản |
| 99 | [PY02003](List/PY02003.py) | Dãy số Hamming | Trung bình |
| 100 | [PY02004](List/PY02004.py) | Dãy số nhị phân | Cơ bản |
| 101 | [PY02005](List/PY02005.py) | Cặp nghịch thế | Cơ bản |
| 102 | [PY02006](List/PY02006.py) | Dãy số phù hợp | Cơ bản |
| 103 | [PY02007](List/PY02007.py) | Chia dư cho 42 | Cơ bản |
| 104 | [PY02008](List/PY02008.py) | Khoảng cách nguyên tố | Cơ bản |
| 105 | [PY02009](List/PY02009.py) | Trúng thưởng | Cơ bản |
| 106 | [PY02010](List/PY02010.py) | Lớn nhất và nhỏ nhất | Cơ bản |
| 107 | [PY02011](List/PY02011.py) | Biến đổi về dãy bằng nhau | Cơ bản |
| 108 | [PY02012](List/PY02012.py) | Sắp xếp chẵn lẻ | Cơ bản |
| 109 | [PY02013](List/PY02013.py) | Biến đổi về 1 | Cơ bản |
| 110 | [PY02014](List/PY02014.py) | Biến đổi nguyên tố | Cơ bản |
| 111 | [PY02015](List/PY02015.py) | Biến đổi dãy số | Cơ bản |
| 112 | [PY02016](List/PY02016.py) | Xuất hiện nhiều lần nhất | Cơ bản |
| 113 | [PY02017](List/PY02017.py) | Tần suất lẻ | Cơ bản |
| 114 | [PY02018](List/PY02018.py) | Số nhỏ nhất còn thiếu | Cơ bản |
| 115 | [PY02019](List/PY02019.py) | Nguyên tố cùng nhau | Cơ bản |
| 116 | [PY02020](List/PY02020.py) | Tính điểm trung bình | Cơ bản |
| 117 | [PY02021](List/PY02021.py) | Dãy con chung của ba dãy số | Cơ bản |
| 118 | [PY02022](List/PY02022.py) | Liệt kê số nguyên tố trong dãy | Cơ bản |
| 119 | [PY02023](List/PY02023.py) | Sắp xếp theo tổng chữ số | Cơ bản |
| 120 | [PY02024](List/PY02024.py) | Sắp xếp theo tích chữ số | Cơ bản |
| 121 | [PY02025](List/PY02025.py) | Tập hợp số nguyên | Cơ bản |
| 122 | [PY02026](List/PY02026.py) | Tập hợp số bằng nhau | Cơ bản |
| 123 | [PY02027](List/PY02027.py) | Tách số và sắp xếp | Nâng cao |
| 124 | [PY02028](List/PY02028.py) | Sắp xếp nguyên tố | Cơ bản |
| 125 | [PY02029](List/PY02029.py) | Bầu cử | Cơ bản |
| 126 | [PY02030](List/PY02030.py) | Phân chia nguyên tố | Cơ bản |
| 127 | [PY02031](Conditional_Statements/PY02031.py) | Kiểm tra nguyên tố | Cơ bản |
| 128 | [PY02032](List/PY02032.py) | Liệt kê các số có hai chữ số tăng dần | Cơ bản |
| 129 | [PY02033](List/PY02033.py) | Liệt kê các số có hai chữ số theo thứ tự xuất hiện | Cơ bản |
| 130 | [PY02034](List/PY02034.py) | Đếm các số có hai chữ số | Cơ bản |
| 131 | [PY02035](List/PY02035.py) | Ngưỡng tối thiểu | Cơ bản |
| 132 | [PY02036](List/PY02036.py) | Liệt kê cặp số nguyên tố cùng nhau | Cơ bản |
| 133 | [PY02038](Conditional_Statements/PY02038.py) | Đếm cặp đồng xu | Trung bình |
| 134 | [PY02039](List/PY02039.py) | Ma trận – 1 | Cơ bản |
| 135 | [PY02040](List/PY02040.py) | Ma trận – 2 | Cơ bản |
| 136 | [PY02041](List/PY02041.py) | Tổng số nguyên lớn | Trung bình |
| 137 | [PY02042](List/PY02042.py) | Hiệu số nguyên lớn | Trung bình |
| 138 | [PY02043](List/PY02043.py) | Đếm số trong xâu | Trung bình |
| 139 | [PY02045](List/PY02045.py) | Tách đôi và tính tổng | Trung bình |
| 140 | [PY02046](List/PY02046.py) | Phân chia nguyên tố | Trung bình |
| 141 | [PY02048](List/PY02048.py) | Tách nhóm tối ưu | Trung bình |
| 142 | [PY02049](Conditional_Statements/PY02049.py) | Ước số của giai thừa | Nâng cao |
| 143 | [PY02050](List/PY02050.py) | Đoạn liên tiếp nhỏ hơn | Trung bình |
| 144 | [PY02051](List/PY02051.py) | Khôi phục dãy số | Trung bình |
| 145 | [PY02052](List/PY02052.py) | Tính cân đối của ma trận – 1 | Trung bình |
| 146 | [PY02053](List/PY02053.py) | Tính cân đối của ma trận – 2 | Trung bình |
| 147 | [PY02054](List/PY02054.py) | Biến đổi về ma trận vuông | Trung bình |
| 148 | [PY02055](List/PY02055.py) | Số nguyên tố lớn nhất trong ma trận | Trung bình |
| 149 | [PY02056](List/PY02056.py) | Số thuận nghịch lớn nhất trong ma trận | Trung bình |
| 150 | [PY02057](List/PY02057.py) | Số may mắn trong ma trận | Trung bình |
| 151 | [PY02058](List/PY02058.py) | Số đẹp trong ma trận | Trung bình |
| 152 | [PY02059](List/PY02059.py) | Số nguyên tố trong ma trận | Trung bình |
| 153 | [PY02060](List/PY02060.py) | Bài D. Bội số chung nhỏ nhất | Trung bình |
| 154 | [PY02061](List/PY02061.py) | Tính tích chập ma trận | Trung bình |
| 155 | [PY02062](List/PY02062.py) | Dãy số độc đắc | Trung bình |
| 156 | [PY02063](List/PY02063.py) | Tích lớn nhất | Trung bình |
| 157 | [PY02064](Dictionary/PY02064.py) | Biểu thức toán học | Trung bình |
| 158 | [PY02065](List/PY02065.py) | Diện tích toàn phần | Trung bình |
| 159 | [PY02066](List/PY02066.py) | Bài toán đếm | Trung bình |
| 160 | [PY02067](List/PY02067.py) | Dãy số tương thích | Trung bình |
| 161 | [PY02068](List/PY02068.py) | Xử lý ảnh | Trung bình |
| 162 | [PY02069](List/PY02069.py) | Số thuận nghịch trong ma trận | Trung bình |
| 163 | [PY02071](List/PY02071.py) | Tổng các số tự nhiên | Trung bình |
| 164 | [PY02072](List/PY02072.py) | Đoạn con trung bình lớn nhất | Trung bình |
| 165 | [PY02073](List/PY02073.py) | Ký tự giống nhau | Trung bình |
| 166 | [PY02075](List/PY02075.py) | Trục tọa độ | Trung bình |
| 167 | [PY02078](List/PY02078.py) | Tăng – giảm | Trung bình |
| 168 | [PY02090](List/PY02090.py) | Ma trận con tổng bằng K | Trung bình |
| 169 | [PY02091](List/PY02091.py) | Di chuyển tối ưu | Nâng cao |
| 170 | [PY02092](List/PY02092.py) | Bài toán hình học – 2 | Trung bình |
| 171 | [PY02095](List/PY02095.py) | Bàn cờ | Nâng cao |
| 172 | [PY02096](List/PY02096.py) | Vị trí chẵn | Nâng cao |
| 173 | [PY02097](List/PY02097.py) | Dãy con tăng dài nhất 2 chiều | Trung bình |

[↑ Tra cứu nhanh](#tra-cứu-nhanh)

### PY03

| STT | Mã bài | Tên đề | Độ khó |
| ---: | :--- | :--- | :--- |
| 174 | [PY03004](Dictionary/PY03004.py) | Thống kê từ khác nhau | Trung bình |
| 175 | [PY03005](Dictionary/PY03005.py) | Thống kê từ khác nhau theo ngưỡng K | Trung bình |
| 176 | [PY03006](Dictionary/PY03006.py) | Thống kê từ khác nhau không chứa chữ số | Trung bình |
| 177 | [PY03007](Dictionary/PY03007.py) | Xử lý văn bản | Trung bình |
| 178 | [PY03008](Dictionary/PY03008.py) | Đồ thị hình sao | Trung bình |
| 179 | [PY03012](Dictionary/PY03012.py) | Bảng xếp hạng | Trung bình |
| 180 | [PY03013](List/PY03013.py) | Đếm chữ số | Trung bình |
| 181 | [PY03014](Dictionary/PY03014.py) | Biểu thức | Trung bình |
| 182 | [PY03015](Dictionary/PY03015.py) | Chia cắt đồ thị | Trung bình |
| 183 | [PY03016](Dictionary/PY03016.py) | Đếm cặp sử dụng stack | Trung bình |
| 184 | [PY03018](Dictionary/PY03018.py) | Số bước di chuyển ít nhất | Trung bình |
| 185 | [PY0314](Dictionary/PY0314.py) | Xếp nhóm | Trung bình |

[↑ Tra cứu nhanh](#tra-cứu-nhanh)

### PY04

| STT | Mã bài | Tên đề | Độ khó |
| ---: | :--- | :--- | :--- |
| 186 | [PY04001](OOP/PY04001.py) | Lớp Point | Cơ bản |
| 187 | [PY04002](OOP/PY04002.py) | Lớp Rectangle | Cơ bản |
| 188 | [PY04003](OOP/PY04003.py) | Lớp phân số – 1 | Cơ bản |
| 189 | [PY04004](OOP/PY04004.py) | Lớp phân số – 2 | Cơ bản |
| 190 | [PY04005](OOP/PY04005.py) | Lớp Triangle – 1 | Cơ bản |
| 191 | [PY04006](OOP/PY04006.py) | Lớp Triangle – 2 | Cơ bản |
| 192 | [PY04007](OOP/PY04007.py) | Lớp Matrix – 1 | Cơ bản |
| 193 | [PY04008](OOP/PY04008.py) | Lớp Matrix – 2 | Cơ bản |
| 194 | [PY04009](OOP/PY04009.py) | Lớp số phức | Cơ bản |
| 195 | [PY04010](OOP/PY04010.py) | Lớp thí sinh – 1 | Cơ bản |
| 196 | [PY04011](OOP/PY04011.py) | Lớn hơn – nhỏ hơn | Trung bình |
| 197 | [PY04012](OOP/PY04012.py) | Tính điểm chuyên cần | Trung bình |
| 198 | [PY04013](OOP/PY04013.py) | Tính toán lượng mưa | Cơ bản |
| 199 | [PY04014](OOP/PY04014.py) | Bảng điểm | Trung bình |
| 200 | [PY04015](OOP/PY04015.py) | Lập hóa đơn – 1 | Trung bình |
| 201 | [PY04016](OOP/PY04016.py) | Lập hóa đơn – 2 | Trung bình |
| 202 | [PY04017](OOP/PY04017.py) | Tính vận tốc | Trung bình |
| 203 | [PY04018](OOP/PY04018.py) | Xác định trúng tuyển | Trung bình |
| 204 | [PY04019](OOP/PY04019.py) | Tuyển nhân viên | Trung bình |
| 205 | [PY04020](OOP/PY04020.py) | Lập hóa đơn – 3 | Trung bình |
| 206 | [PY04021](OOP/PY04021.py) | Tính toán thời gian | Trung bình |

[↑ Tra cứu nhanh](#tra-cứu-nhanh)

### PYKT0

| STT | Mã bài | Tên đề | Độ khó |
| ---: | :--- | :--- | :--- |
| 207 | [PYKT037](Variable%20and%20Basic%20Data%20Types/PYKT037.py) | Đổi cơ số | Cơ bản |
| 208 | [PYKT038](Variable%20and%20Basic%20Data%20Types/PYKT038.py) | Hệ cơ số 8 | Cơ bản |
| 209 | [PYKT039](List/PYKT039.py) | Dãy số phù hợp | Cơ bản |
| 210 | [PYKT041](List/PYKT041.py) | Đếm cặp đồng xu | Cơ bản |
| 211 | [PYKT058](Dictionary/PYKT058.py) | Đỉnh thắt | Trung bình |
| 212 | [PYKT059](Dictionary/PYKT059.py) | Thành phần liên thông | Trung bình |
| 213 | [PYKT060](Dictionary/PYKT060.py) | Đồ thị đầy đủ | Trung bình |
| 214 | [PYKT064](Dictionary/PYKT064.py) | Không cùng thành phần liên thông | Trung bình |
| 215 | [PYKT065](Variable%20and%20Basic%20Data%20Types/PYKT065.py) | Kiểm tra chia hết | Cơ bản |
| 216 | [PYKT066](List/PYKT066.py) | Dãy con ngắn nhất | Cơ bản |
| 217 | [PYKT067](List/PYKT067.py) | Hoán vị ngược | Cơ bản |
| 218 | [PYKT068](Dictionary/PYKT068.py) | Danh sách môn thi | Trung bình |
| 219 | [PYKT069](List/PYKT069.py) | Danh sách ca thi | Nâng cao |
| 220 | [PYKT070](List/PYKT070.py) | Sắp xếp lịch thi | Nâng cao |
| 221 | [PYKT071](List/PYKT071.py) | Số không giảm trong file nhị phân | Cơ bản |
| 222 | [PYKT072](List/PYKT072.py) | Xoay vòng xâu ký tự | Cơ bản |
| 223 | [PYKT073](List/PYKT073.py) | Xác định thể loại thơ | Cơ bản |
| 224 | [PYKT074](List/PYKT074.py) | Gửi thông báo | Cơ bản |
| 225 | [PYKT075](List/PYKT075.py) | Sao chép danh bạ | Cơ bản |
| 226 | [PYKT076](OOP/PYKT076.py) | Danh sách phim | Nâng cao |
| 227 | [PYKT077](OOP/PYKT077.py) | Lịch thi học kỳ | Nâng cao |
| 228 | [PYKT078](List/PYKT078.py) | Sắp xếp dãy số | Cơ bản |
| 229 | [PYKT079](List/PYKT079.py) | Điền số | Cơ bản |
| 230 | [PYKT080](Variable%20and%20Basic%20Data%20Types/PYKT080.py) | Thống kê dịch tễ | Cơ bản |
| 231 | [PYKT081](Variable%20and%20Basic%20Data%20Types/PYKT081.py) | Địa chỉ IP | Cơ bản |
| 232 | [PYKT082](Variable%20and%20Basic%20Data%20Types/PYKT082.py) | Tính điểm thi IELTS | Cơ bản |
| 233 | [PYKT083](List/PYKT083.py) | Thu phí xe ô tô | Cơ bản |
| 234 | [PYKT084](List/PYKT084.py) | Câu hỏi theo chủ đề – 1 | Cơ bản |
| 235 | [PYKT085](List/PYKT085.py) | Câu hỏi theo chủ đề – 2 | Cơ bản |
| 236 | [PYKT086](List/PYKT086.py) | Chuyển đổi nhị phân | Cơ bản |
| 237 | [PYKT087](List/PYKT087.py) | Số đặc biệt | Cơ bản |
| 238 | [PYKT088](Variable%20and%20Basic%20Data%20Types/PYKT088.py) | Số có 9 ước số | Cơ bản |
| 239 | [PYKT089](List/PYKT089.py) | Sắp xếp chẵn lẻ | Cơ bản |
| 240 | [PYKT090](List/PYKT090.py) | Danh sách email | Trung bình |
| 241 | [PYKT091](List/PYKT091.py) | Tìm từ thuận nghịch dài nhất | Trung bình |
| 242 | [PYKT092](OOP/PYKT092.py) | Điểm tuyển sinh | Nâng cao |
| 243 | [PYKT093](OOP/PYKT093.py) | Tính điểm trung bình | Nâng cao |
| 244 | [PYKT094](OOP/PYKT094.py) | Tính lương | Nâng cao |
| 245 | [PYKT095](OOP/PYKT095.py) | Tính tiền điện | Nâng cao |
| 246 | [PYKT096](OOP/PYKT096.py) | Danh sách thi lập trình | Nâng cao |
| 247 | [PYKT097](OOP/PYKT097.py) | Chuẩn hóa câu | Nâng cao |
| 248 | [PYKT098](Dictionary/PYKT098.py) | Loại bỏ số nguyên | Trung bình |
| 249 | [PYKT099](List/PYKT099.py) | Hiệu của hai tập từ | Nâng cao |

[↑ Tra cứu nhanh](#tra-cứu-nhanh)

### PYKT1

| STT | Mã bài | Tên đề | Độ khó |
| ---: | :--- | :--- | :--- |
| 250 | [PYKT12005](List/PYKT12005.py) | Phân hoạch dân cư | Nâng cao |
| 251 | [PYKT12006](List/PYKT12006.py) | Khuyến mại | Nâng cao |
| 252 | [PYKT12007](List/PYKT12007.py) | Training hệ thống A.I | Nâng cao |
| 253 | [PYKT12008](List/PYKT12008.py) | Mua quà | Nâng cao |
| 254 | [PYKT12009](List/PYKT12009.py) | Dãy số yếu nhất | Nâng cao |
| 255 | [PYKT12010](List/PYKT12010.py) | Mái nhà | Nâng cao |
| 256 | [PYKT12011](List/PYKT12011.py) | Xác suất chọn bit | Nâng cao |
| 257 | [PYKT12012](List/PYKT12012.py) | Vẫn là xác suất chọn bit | Nâng cao |
| 258 | [PYKT12019](List/PYKT12019.py) | Phần tử chốt | Nâng cao |
| 259 | [PYKT12022](List/PYKT12022.py) | Phép toán OR | Nâng cao |
| 260 | [PYKT12026](List/PYKT12026.py) | 2X-Y | Nâng cao |
| 261 | [PYKT12027](List/PYKT12027.py) | Đếm cặp nghịch thế | Nâng cao |
| 262 | [PYKT13006](Dictionary/PYKT13006.py) | Tìm chữ số | Nâng cao |
| 263 | [PYKT13007](List/PYKT13007.py) | Tổng chuỗi ma trận | Nâng cao |
| 264 | [PYKT13008](List/PYKT13008.py) | Giải hệ phương trình tuyến tính | Nâng cao |
| 265 | [PYKT13009](List/PYKT13009.py) | Tính tổng 1 | Nâng cao |
| 266 | [PYKT13010](List/PYKT13010.py) | Tính tổng 2 | Nâng cao |
| 267 | [PYKT13011](Dictionary/PYKT13011.py) | Quân mã | Nâng cao |
| 268 | [PYKT13012](List/PYKT13012.py) | Tổng Fibonacci | Nâng cao |
| 269 | [PYKT13013](List/PYKT13013.py) | Tính tổng trên ma trận | Nâng cao |
| 270 | [PYKT13014](List/PYKT13014.py) | Số lớn nhất và nhỏ nhất | Nâng cao |
| 271 | [PYKT13015](List/PYKT13015.py) | Tính lũy thừa | Nâng cao |
| 272 | [PYKT13016](List/PYKT13016.py) | Số mũ | Nâng cao |
| 273 | [PYKT13017](List/PYKT13017.py) | Bộ ba số Pytago (bản khó) | Nâng cao |
| 274 | [PYKT13025](List/PYKT13025.py) | Đoàn quân tốc hành | Nâng cao |
| 275 | [PYKT13026](List/PYKT13026.py) | Ghép hình | Nâng cao |
| 276 | [PYKT13038](OOP/PYKT13038.py) | Hình tròn – 1 | Nâng cao |
| 277 | [PYKT13039](OOP/PYKT13039.py) | Hình tròn – 2 | Nâng cao |
| 278 | [PYKT13040](OOP/PYKT13040.py) | Hình tròn – 3 | Nâng cao |
| 279 | [PYKT14003](Dictionary/PYKT14003.py) | Hexagram | Nâng cao |
| 280 | [PYKT14004](List/PYKT14004.py) | Cân bằng | Nâng cao |
| 281 | [PYKT14006](List/PYKT14006.py) | Phép toán | Nâng cao |
| 282 | [PYKT14019](List/PYKT14019.py) | Đầu bếp | Nâng cao |
| 283 | [PYKT14020](List/PYKT14020.py) | Đội quân hoàng gia | Nâng cao |
| 284 | [PYKT14023](List/PYKT14023.py) | Giá trị nhị phân | Nâng cao |
| 285 | [PYKT14031](List/PYKT14031.py) | Trò chơi trí tuệ | Nâng cao |
| 286 | [PYKT14034](List/PYKT14034.py) | Dãy bít nhị phân | Nâng cao |

[↑ Tra cứu nhanh](#tra-cứu-nhanh)

### PYKT2

| STT | Mã bài | Tên đề | Độ khó |
| ---: | :--- | :--- | :--- |
| 287 | [PYKT2041](List/PYKT2041.py) | Tam giác vuông cân | Nâng cao |
| 288 | [PYKT2042](List/PYKT2042.py) | Ghép cặp | Nâng cao |
| 289 | [PYKT2047](Dictionary/PYKT2047.py) | Thiết kế đập thủy điện | Nâng cao |
| 290 | [PYKT2048](Dictionary/PYKT2048.py) | Ứng dụng stack trong Python | Nâng cao |
| 291 | [PYKT2049](Dictionary/PYKT2049.py) | Bình thông nhau | Nâng cao |
| 292 | [PYKT2052](Dictionary/PYKT2052.py) | Xử lý rời rạc hóa dữ liệu | Nâng cao |
| 293 | [PYKT2053](Dictionary/PYKT2053.py) | Phân hoạch tập hợp | Nâng cao |
| 294 | [PYKT2077](List/PYKT2077.py) | Số đặc biệt (bản khó) | Nâng cao |
| 295 | [PYKT2078](List/PYKT2078.py) | K bit 0 | Nâng cao |
| 296 | [PYKT2079](Dictionary/PYKT2079.py) | Số lộc phát (bản khó) | Nâng cao |
| 297 | [PYKT2080](List/PYKT2080.py) | Xâu con | Nâng cao |

[↑ Tra cứu nhanh](#tra-cứu-nhanh)

### TH

| STT | Mã bài | Tên đề | Độ khó |
| ---: | :--- | :--- | :--- |
| 298 | [TH0004](ICPC/TH0004.py) | Thực hành 4 | — |
| 299 | [TH0006](ICPC/TH0006.py) | Thực hành 6 | — |

## Góp ý

Bạn có thể [mở issue](https://github.com/hoanganh1601/PTIT-Code-Archive/issues/new) kèm **mã bài**, **dữ liệu vào**, **kết quả mong đợi** và **kết quả thực tế**. Nếu gửi bản sửa, hãy kèm một ví dụ để người khác có thể kiểm tra lại.

[↑ Tra cứu nhanh](#tra-cứu-nhanh) · [Chạy thử](#chạy-thử) · [@hoanganh1601](https://github.com/hoanganh1601)
