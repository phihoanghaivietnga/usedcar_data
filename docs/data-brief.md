### docs/data-brief.md

## **DATA RECONNAISSANCE & CLEANING STRATEGY**

### **1. Cleaning Rules**

Dựa trên kết quả recon thực tế, hệ thống cần áp dụng các rule làm sạch sau trước khi đưa vào phân tích:

* **R1 - Cột `seller**`: Loại bỏ 3 dòng có giá trị "gewerblich". Vì 99.99% dữ liệu là "privat", biến này không có giá trị phân tích, có thể drop cột sau khi lọc.


* **R2 - Cột `offerType**`: Loại bỏ 12 dòng có giá trị "Gesuch". Lấy 99.99% dữ liệu "Angebot" và drop cột.


* **R3 - Cột `yearOfRegistration**`: Lọc lấy xe trong khoảng năm từ 1950 đến 2016. Ước tính mất khoảng 14.956 dòng ngoài khoảng. Lý do: Dữ liệu crawl năm 2016 nên xe đăng ký sau 2016 là lỗi logic, xe trước 1950 quá cũ hoặc sai sót nhập liệu.


* **R4 - Cột `price` (Giá bằng 0)**: Loại bỏ 10.776 dòng có `price` = 0. Lý do: Đây là các tin đăng thiếu thông tin giá thực tế.


* **R5 - Cột `price` (Outliers)**: Lọc lấy các xe có `price` <= 150.000€ (tương đương p99). Lý do: Loại bỏ các nhiễu như giá 2.1 tỷ Euro không phản ánh đúng thị trường xe cũ đại chúng. Mức median của thị trường chỉ đang là 2.950€.


* **R6 - Cột `powerPS**`: Lọc lấy xe có 30 <= powerPS <= 600. Ước tính loại bỏ 40.812 dòng bằng 0 và 305 dòng lớn hơn 1000. Lý do: Công suất bằng 0 là thiếu dữ liệu, trên 1000 mã lực (lên tới 20.000) là sai thực tế.


* **R7 - Cột Date (`dateCrawled`, `dateCreated`, `lastSeen`)**: Chuyển đổi định dạng từ string sang datetime để phục vụ tính toán chuỗi thời gian.


* **R8 - Cột `kilometer**`: Giữ nguyên do dữ liệu đã được làm gọn thành 13 giá trị rời rạc từ 5.000 đến 150.000.



### **2. Derived Fields (Trường dữ liệu phái sinh)**

* **`car_age`**: Tính bằng công thức `2016 - yearOfRegistration`.


* **`days_listed`**: Tính bằng công thức `lastSeen - dateCreated` (Đơn vị: Ngày).


* **`price_per_km`**: Tính bằng công thức `price / kilometer`.



### **3. Xử lý Null Strategy**

* **`notRepairedDamage` (Null 19.4%)**: Không drop vì tỷ lệ quá cao. Giữ NaN, exclude khi tính KPI 5.


* **`vehicleType` (Null 10.2%) & `fuelType` (Null 9%)**: Fill giá trị null bằng "other" để giữ nguyên thông tin giá và dòng xe.


* **`model` (Null 5.5%) & `gearbox` (Null 5.4%)**: Giữ NaN, dùng dropna khi groupby.



### **4. Định nghĩa 10 KPI Core**

* **KPI 1 - Market Size & Averages**: Tính tổng số xe (Count rows), `Average(price)`, `Average(kilometer)`. Filter: Dữ liệu đã qua Clean.


* **KPI 2 - Depreciation Curve**: Tính `Average(price)` nhóm theo `yearOfRegistration`. Filter: Dữ liệu đã qua Clean.


* **KPI 3 - Market Share by Brand/Model**: Tính `% Count(rows)` nhóm theo `brand` và `model`. Filter: Dữ liệu đã qua Clean.


* **KPI 4 - Gearbox Premium**: Tỷ lệ chênh lệch `% = (Avg(price) của automatik - Avg(price) của manuell) / Avg(price) của manuell`. Filter: Cùng `yearOfRegistration`.


* **KPI 5 - Damage Penalty**: Tỷ lệ sụt giảm `% = (Avg(price) của ja - Avg(price) của nein) / Avg(price) của nein`. Filter: Dựa trên cột `notRepairedDamage`.


* **KPI 6 - Liquidity Speed**: Tính `Average(days_listed)` nhóm theo `brand` và `model`. Xếp hạng để tìm xe thanh khoản nhanh nhất.


* **KPI 7 - ODO Impact**: Tính `Average(price)` nhóm theo `kilometer`. Đánh giá chênh lệch giá trị tại threshold `kilometer = 150000` so với các mức dưới 150.000.


* **KPI 8 - Power & Price Correlation**: Tìm khoảng giá trị phổ biến nhất (Mode/Binning) của `powerPS`. Đánh giá tương quan (Correlation Coefficient) giữa `powerPS` và `price`.


* **KPI 9 - Geo Hotspots**: Đếm số lượng giao dịch và `Average(price)` gom cụm theo `Lattitude` và `Longitude`.


* **KPI 10 - Underpriced Ratio**: Đếm số lượng xe thỏa mãn: `yearOfRegistration >= 2003`, `notRepairedDamage = 'nein'`, `kilometer < 125000`, `price < P25(price) của model tương ứng`.
