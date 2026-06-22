### docs/architecture.md

## **SYSTEM ARCHITECTURE & PIPELINE DESIGN**

### **1. Tech Stack Decision**

Dựa trên các ràng buộc của dự án (371.404 dòng, chạy local, không deploy lên server và yêu cầu tính tương tác), tech stack sau được lựa chọn:

* **Package Management**: `uv` (Trình cài đặt và phân giải package Python tốc độ cao).
* **Data Processing (Cleaning & Engineering)**: `pandas` và `numpy`. `pandas` cực kỳ hiệu quả cho các thao tác in-memory trên một dataset khoảng 371k dòng, loại bỏ nhu cầu sử dụng database quan hệ.
* **Visualization**: `plotly`. Cung cấp các biểu đồ (Line chart, Bar chart) có tính tương tác cao, cần thiết cho dashboard mà không cần phụ thuộc vào các thư viện frontend phức tạp.
* **Dashboard Framework**: `streamlit`.
* **Lý do**: PRD (Epic 2) bắt buộc phải có các input động từ người dùng (Dropdown filter cho brand, model, và year) để tính toán ngay lập tức các mức giá P99/Min/Max/Avg. Một file HTML tĩnh không thể chạy các phép tính tổng hợp (aggregation) bằng Python hoặc xử lý filter động trên một dataset lớn mà không phải viết quá nhiều custom JavaScript. `streamlit` chạy hoàn toàn ở local, liên kết trực tiếp với `pandas` DataFrame, hỗ trợ sẵn các input tương tác và đáp ứng hoàn hảo ràng buộc "không deploy lên server".



### **2. Pipeline Design**

Workflow xử lý dữ liệu được chia thành 4 bước tuần tự để đảm bảo tính module và dễ dàng debug:

* **Step 1: `clean_data.py**`
* **Input**: `data/raw/Used_Car_Sales_dataset.csv`
* **Processing**: Thực thi các Rule từ R1 đến R8 (xử lý điểm bất thường trong seller, offerType, yearOfRegistration, price, powerPS và convert datetime). Xử lý missing values dựa trên chiến lược đã định.
* **Output**: `data/processed/cleaned_data.parquet` (Định dạng Parquet được chọn thay vì CSV để có tốc độ read/write nhanh hơn và bảo toàn data type).


* **Step 2: `feature_engineering.py**`
* **Input**: `data/processed/cleaned_data.parquet`
* **Processing**: Tạo ra các derived fields bao gồm `car_age`, `days_listed`, và `price_per_km`.
* **Output**: `data/processed/featured_data.parquet`


* **Step 3: `eda_insights.py**`
* **Input**: `data/processed/featured_data.parquet`
* **Processing**: Tính toán 10 KPI core đã được định nghĩa trong Data Brief. Tạo ra các thống kê tóm tắt tĩnh để validate tính toàn vẹn của dữ liệu trước khi tích hợp vào dashboard.
* **Output**: `reports/kpi_metrics.json` và các log của quá trình cleaning/processing.


* **Step 4: `app.py` (Dashboard)**
* **Input**: `data/processed/featured_data.parquet`
* **Processing**: Phục vụ giao diện người dùng (UI) cho Epic 1 (Market Overview), Epic 2 (Price Lookup), Epic 3 (Liquidity Ranking), và Epic 4 (Underpriced Alert) bằng cách sử dụng các component của `streamlit`.
* **Output**: Giao diện web local truy cập qua trình duyệt (`localhost:8501`).



### **3. File Structure**

Cấu trúc thư mục và file sau đây phải được duy trì sau khi build xong:

```text
usedcar_data/
├── data/
│   ├── raw/
│   │   └── used_cars_listings.csv
│   └── processed/
│       ├── cleaned_data.parquet
│       └── featured_data.parquet
├── docs/
│   ├── data-brief.md
│   ├── prd.md
│   └── architecture.md
├── reports/
│   ├── cleaning_report.txt
│   └── kpi_metrics.json
├── src/
│   ├── clean_data.py
│   ├── feature_engineering.py
│   ├── eda_insights.py
│   └── app.py
├── .python-version
├── pyproject.toml
└── uv.lock

```

### **4. Coding Standards**

Để đảm bảo tính nhất quán và dễ bảo trì (maintainability), các coding standards sau phải được tuân thủ nghiêm ngặt trong quá trình implement:

* **Ngôn ngữ code và comment**: Toàn bộ source code, variables, functions, và inline comments phải được viết bằng tiếng Anh.
* **Tạo Cleaning Report**: Mỗi script tham gia vào quá trình data transformation (`clean_data.py`, `feature_engineering.py`) phải tính toán số dòng (row count) ban đầu và số dòng sau cùng. Script phải in (print) rõ ràng ra console chính xác số lượng dòng bị loại bỏ bởi từng rule cụ thể (từ R1 đến R8).
* **Cơ chế Error Handling**: Các thao tác File I/O phải bao gồm block `try-except`. Nếu file input (ví dụ: `used_cars_listings.csv` hoặc `cleaned_data.parquet`) không tồn tại ở đường dẫn (path) được chỉ định, script phải bắt lỗi `FileNotFoundError`, in ra một error message rõ ràng chỉ ra path bị thiếu và chấm dứt quá trình chạy ngay lập tức bằng cách sử dụng `sys.exit(1)`.
* **Path Conventions**: Tất cả file path trong code phải là relative path (đường dẫn tương đối) trỏ từ root directory của dự án (ví dụ: `data/processed/cleaned_data.parquet`) bằng cách sử dụng thư viện `pathlib` để đảm bảo tính tương thích chéo (cross-platform) giữa Windows, macOS và Linux. Đảm bảo không sử dụng absolute path (đường dẫn tuyệt đối) hardcode.