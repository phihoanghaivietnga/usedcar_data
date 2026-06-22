### docs/prd.md

## **PRODUCT REQUIREMENTS DOCUMENT (PRD) - USED CAR MARKET DASHBOARD**

### **Epic 1: Market Overview Dashboard**

Mục tiêu: Cung cấp cái nhìn toàn cảnh về quy mô và các chỉ số trung bình của thị trường xe cũ dựa trên tệp dữ liệu 371.404 dòng.

* **Story 1.1: KPI Cards Tổng Quan**
* **User Story**: Là Giám đốc Chiến lược, tôi muốn xem các chỉ số tổng quan (Tổng số xe, Giá trung bình, ODO trung bình) để nắm bắt quy mô thị trường.


* **Acceptance Criteria**:
1. Hiển thị card đếm tổng số xe hợp lệ sau khi loại bỏ nhiễu.


2. Hiển thị card Giá trung bình (Đơn vị: Euro), so sánh tương quan với mức Median là 2.950€.


3. Hiển thị card Số km lăn bánh trung bình dựa trên 13 mốc kilometer có sẵn.




* **Input**: Dữ liệu đã clean.
* **Output**: 3 Metric Cards trên cùng giao diện.


* **Story 1.2: Biểu đồ Khấu hao và Tương quan ODO**
* **User Story**: Là Chuyên viên Phân tích, tôi muốn xem biểu đồ đường (Line chart) thể hiện giá trung bình theo từng năm đăng ký và thanh bar chart thể hiện sụt giá khi chạm mốc 150.000 km.


* **Acceptance Criteria**:
1. Line chart trục X là `yearOfRegistration` (1950-2016), trục Y là `Average(price)`.


2. Bar chart trục X là mốc `kilometer`, trục Y là `Average(price)`.


3. Nhấn mạnh sự sụt giảm giá trị tại cột 150.000 km.




* **Input**: `yearOfRegistration`, `kilometer`, `price`.


* **Output**: Line chart và Bar chart tương tác.



### **Epic 2: Price Lookup (Tra cứu giá an toàn)**

Mục tiêu: Cung cấp công cụ định giá nhanh cho đội ngũ thu mua để tránh mua hớ.

* **Story 2.1: Bộ lọc Tra cứu Giá theo Dòng xe**
* **User Story**: Là Nhân viên Thu mua, tôi muốn nhập tên thương hiệu, dòng xe và năm đăng ký để tra cứu ngay khoảng giá Min/Max/Average.


* **Acceptance Criteria**:
1. Có 3 Dropdown filters: `brand`, `model`, `yearOfRegistration`.


2. Hiển thị bảng kết quả tính toán động: Min Price, Average Price, Max Price dựa trên P99 (tối đa 36.000€).


3. Hiển thị chênh lệch giá % giữa xe số tự động (`automatik`) và số sàn (`manuell`) của mẫu xe đó.




* **Input**: Input filter từ User.
* **Output**: Bảng thông số giá và % chênh lệch hộp số.



### **Epic 3: Liquidity Ranking (Bảng xếp hạng Thanh khoản)**

Mục tiêu: Cảnh báo rủi ro tồn kho, tìm ra các dòng xe bán chạy nhất.

* **Story 3.1: Bảng Xếp hạng Tốc độ Bán**
* **User Story**: Là Quản lý Kho bãi, tôi muốn xem thời gian tồn kho trung bình của từng dòng xe để quyết định ưu tiên nhập hàng.


* **Acceptance Criteria**:
1. Bảng dữ liệu hiển thị `brand`, `model`, `Average(days_listed)`.


2. Bảng được sort mặc định theo `days_listed` tăng dần ("vua thanh khoản" lên đầu).


3. Có màu cảnh báo (Heatmap) cho các dòng xe có `days_listed` vượt quá trung bình toàn ngành.




* **Input**: `days_listed` được phái sinh từ `lastSeen` và `dateCreated`.


* **Output**: Data Table có sort và conditional formatting.



### **Epic 4: Underpriced Alert (Hệ thống săn giá hời)**

Mục tiêu: Gợi ý các cơ hội thu mua tối ưu lợi nhuận cao nhất cho doanh nghiệp.

* **Story 4.1: Danh sách Cảnh báo Mua gầm giá**
* **User Story**: Là Chuyên viên Thu mua, tôi muốn có một danh sách cập nhật các xe thỏa mãn tiêu chuẩn kỹ thuật nghiêm ngặt và đang bán dưới giá trị thị trường.


* **Acceptance Criteria**:
1. Danh sách chỉ hiển thị xe có `yearOfRegistration >= 2003`.


2. Chỉ hiển thị xe `notRepairedDamage = 'nein'` (Không đâm đụng).


3. Chỉ hiển thị xe `kilometer < 150000`.


4. Thuật toán tự động đối chiếu: `price < Phân vị 25% (25th Percentile)` của dòng xe (`model`) đó.




* **Input**: Tập điều kiện filter tự động từ Data Pipeline.


* **Output**: Bảng danh sách xe (Listings) kèm giá trị thực tế và giá trị phân vị 25% để so sánh.