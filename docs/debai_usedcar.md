## **ĐỀ TÀI: PHÂN TÍCH THỊ TRƯỜNG VÀ XÂY DỰNG CHIẾN LƯỢC ĐỊNH GIÁ Ô TÔ ĐÃ QUA SỬ DỤNG (USED-CAR MARKET INSIGHTS)**

### **I. TỔNG QUAN DỰ ÁN (PROJECT OVERVIEW)**

* **Vị trí đảm nhiệm:** Chuyên viên Phân tích Dữ liệu Thị trường (Market Data Analyst).  
* **Doanh nghiệp mục tiêu:** NextDrive – Nền tảng công nghệ chuyên thu mua, định giá và phân phối ô tô cũ quy mô lớn tại Châu Âu.  
* **Bối cảnh:** Thị trường ô tô đã qua sử dụng biến động cực kỳ phức tạp dựa vào thương hiệu, số năm sử dụng, loại động cơ và tình trạng thực tế của xe. Để tối ưu hóa biên lợi nhuận thu mua và đẩy nhanh tốc độ bán hàng, bộ phận Data Engineering của công ty đã thu thập dữ liệu (crawl) từ các sàn thương mại điện tử ô tô hàng đầu trong năm 2016 (với tệp dữ liệu mẫu used\_cars\_listings.csv).  
* **Nhiệm vụ:** Bạn có trách nhiệm làm sạch dữ liệu, xây dựng một hệ thống báo cáo (Dashboard) tổng quan thị trường, bóc tách các yếu tố cấu thành giá và đưa ra bộ khung định giá (Pricing Matrix) giúp doanh nghiệp không bị mua hớ hoặc chôn vốn do tồn kho lâu.

### **II. KIẾN THỨC NỀN TẢNG & KHUNG PHÂN TÍCH (ANALYTICS FRAMEWORK)**

Để giải bài toán kinh doanh xe cũ, nhà phân tích cần bám sát các khái niệm khấu hao và hành vi thị trường:

1. **Hao mòn tự nhiên (Depreciation Curve):** Số năm sử dụng (Tính từ yearOfRegistration) và số Kilomet đã chạy (kilometer) tác động tuyến tính như thế nào đến giá trị xe?  
2. **Thông số kỹ thuật (Technical Spec Drivers):** Hộp số (gearbox), loại nhiên liệu (fuelType), công suất động cơ (powerPS) ảnh hưởng ra sao tới thị hiếu và giá bán?  
3. **Hành vi bán hàng (Market Behavior):** Thời gian tin đăng tồn tại (Khoảng cách từ ngày đăng dateCreated đến ngày hiển thị cuối lastSeen) phản ánh tốc độ thanh khoản của dòng xe nào cao nhất?

### **III. THÔNG TIN THUỘC TÍNH BỘ DỮ LIỆU (DATA DICTIONARY)**

Tệp dữ liệu mẫu bao gồm các trường dữ liệu thực tế sau từ hệ thống crawl:

* dateCrawled: Thời gian hệ thống ghi nhận tin đăng.  
* name: Tên đầy đủ của tiêu đề bán xe (Chứa chi tiết phiên bản, option, hệ thống điều hòa...).  
* seller / offerType: Phân loại người bán (privat \- Cá nhân) và Loại ưu đãi (Angebot \- Chào bán).  
* price: Giá bán mong muốn của chiếc xe (Đơn vị: Euro).  
* abtest: Biến số thử nghiệm giao diện tin đăng (test / control).  
* vehicleType: Kiểu dáng dòng xe (limousine, kleinwagen, kombi...).  
* yearOfRegistration / monthOfRegistration: Năm và tháng đăng ký xe lần đầu (Dùng tính tuổi thọ xe).  
* gearbox: Loại hộp số (manuell \- Số sàn, automatik \- Số tự động).  
* powerPS: Công suất động cơ (Tính theo mã lực \- PS).  
* model / brand: Dòng xe (golf) và Thương hiệu sản xuất (volkswagen).  
* kilometer: Số Kilomet xe đã lăn bánh.  
* fuelType: Loại nhiên liệu sử dụng (benzin \- Xăng, diesel \- Dầu...).  
* notRepairedDamage: Tình trạng đâm đụng/hỏng hóc chưa sửa chữa (ja \- Có, nein \- Không).  
* dateCreated: Ngày tin đăng được khởi tạo trên sàn.  
* postalCode / Lattitude / Longitude: Mã bưu chính và Tọa độ địa lý của nơi bán xe.  
* lastSeen: Thời điểm hệ thống nhìn thấy tin đăng lần cuối (Xe đã bán hoặc gỡ bài).

### **IV. THỬ THÁCH VÀ 10 CÂU HỎI CHIẾN LƯỢC CẦN GIẢI QUYẾT**

Học viên hãy sử dụng SQL, Python hoặc Power BI để làm sạch các dữ liệu nhiễu (loại bỏ xe đời quá sâu hoặc sai giá) và giải quyết trọn vẹn 10 câu hỏi cốt lõi:

1. **Chân dung thị trường (Market Overview):** Tổng quy mô thị trường xe cũ trong tệp dữ liệu là bao nhiêu xe? Mức giá bán trung bình (Average Price) và số kilomet trung bình của thị trường là bao nhiêu?  
2. **Ma trận khấu hao (Depreciation Analysis):** Mức độ mất giá của xe diễn ra như thế nào theo thời gian? Hãy tính toán giá trung bình của xe theo từng năm đăng ký (yearOfRegistration).  
3. **Sức mạnh thương hiệu & Dòng xe (Brand & Model):** Thương hiệu nào đang chiếm thị phần lớn nhất trên sàn? Dòng xe cụ thể nào (Ví dụ: Volkswagen Golf) có tần suất xuất hiện nhiều nhất?  
4. **Tác động của hộp số (Gearbox Premium):** Xe số tự động (automatik) có giá bán chênh lệch trung bình bao nhiêu % so với xe số sàn (manuell) cùng năm đăng ký?  
5. **Biến số "Đâm đụng" (Damage Penalty):** Việc xe có vết hỏng hóc chưa sửa chữa (notRepairedDamage \= ja) làm sụt giảm trung bình bao nhiêu phần trăm giá trị của một chiếc xe so với xe nguyên bản?  
6. **Tốc độ thanh khoản (Liquidity Speed):** Tính khoảng thời gian trung bình (số ngày) từ khi đăng bài (dateCreated) cho đến khi mất dấu (lastSeen). Dòng xe nào có tốc độ bán nhanh nhất (thời gian tồn kho ngắn nhất)?  
7. **Phân tích mối quan hệ ODO & Giá:** Số Kilomet đã chạy (kilometer) ảnh hưởng ra sao tới giá? Khi xe vượt ngưỡng 150,000 km, giá trị của xe bị giảm sút đột ngột như thế nào?  
8. **Tương quan Mã lực & Phân khúc (Power vs. Price):** Có mối tương quan thuận giữa công suất mã lực (powerPS) và giá bán không? Hãy tìm ra khoảng công suất (Mã lực) phổ biến nhất được người dùng chào bán.  
9. **Phân vùng địa lý (Geographic Clusters):** Dựa vào dữ liệu tọa độ (Lattitude, Longitude), khu vực địa lý nào (vùng/thành phố) đang có hoạt động giao dịch xe cũ sôi động nhất và giá xe trung bình tại đó có đắt hơn vùng khác không?  
10. **Hệ thống cảnh báo "Giá hời" (Underpriced Alert List):** Hãy viết một câu lệnh (hoặc tạo bộ lọc) tìm ra các chiếc xe có mức giá hời nhất: Đời xe từ năm 2003 trở lên, chưa từng đâm đụng (notRepairedDamage \= nein), số km dưới 150,000 km nhưng có giá bán nằm dưới mức phân vị 25% (25th Percentile) của dòng xe đó để gợi ý cho đội ngũ thu mua của công ty.

### **V. TIÊU CHÍ ĐÁNH GIÁ ĐẦU RA (DELIVERABLES)**

* **Kỹ năng làm sạch dữ liệu (Data Cleansing):** Phải xử lý được các dữ liệu lỗi cực kỳ phổ biến của ngành crawl xe (Ví dụ: năm đăng ký lỗi \> 2026 hoặc \< 1900, giá xe bằng 0, mã lực bằng 0...).  
* **Thiết kế Dashboard tương tác:** Báo cáo phải cho phép bộ phận thu mua gõ tên dòng xe, năm sản xuất để lập tức tra cứu ra khoảng giá an toàn (Min/Max/Average Price).  
* **Insight Vận hành:** Đưa ra được kết luận dòng xe nào là "vua thanh khoản" để ưu tiên gom hàng, dòng xe nào tồn kho lâu để phòng tránh rủi ro đọng vốn.

