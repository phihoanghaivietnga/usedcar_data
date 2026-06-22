# NextDrive — Used Car Market Insights
## Dữ liệu: eBay Kleinanzeigen Đức, 2016 | 311.768 xe sau làm sạch

---

## 1. Chân dung thị trường
- Tổng số xe: 311.768
- Giá trung vị: 3.500€ (dùng median, không dùng mean vì bị kéo bởi outlier)
- Số km trung bình: 125.536 km
- Brand dẫn đầu thị phần: volkswagen với 21,35% tổng listing

## 2. Đường cong khấu hao
- Xe đời 2015-2016 giá trung bình: ~31.613€ (2015: 26.248€, 2016: 3.998€)
- Xe đời 2005-2008 giá trung bình: ~7.721€ (2005: 5.468€, 2006: 6.839€, 2007: 8.112€, 2008: 9.565€)
- Xe đời 1995-2000 giá trung bình: ~1.989€ (1995: 1.699€, 1996: 1.583€, 1997: 1.542€, 1998: 1.725€, 1999: 1.795€, 2000: 2.100€)
- Nhận xét: giá giảm mạnh nhất ở giai đoạn từ năm 2015 sang 2016 — giá giảm hơn 85% từ 26.248€ xuống còn 3.998€. Đây là giai đoạn xe được đưa ra thị trường lần đầu với giá mới rất cao, sau đó giảm mạnh khi chuyển sang năm model mới.

## 3. Gearbox Premium
- Xe số tự động đắt hơn số sàn 122,14% khi tính toàn thị trường
  - Giá trung bình số sàn: 4.925€
  - Giá trung bình số tự động: 10.940€
- Cảnh báo: con số này bị nhiễu bởi brand và đời xe —
  cần filter cùng model để so sánh có ý nghĩa

## 4. Damage Penalty
- Xe có hỏng hóc chưa sửa rẻ hơn xe nguyên bản 67,51%
- Giá trung bình xe nguyên bản: 7.205€
- Giá trung bình xe hỏng: 2.341€

## 5. Vua thanh khoản — Ưu tiên thu mua
Top 3 model từ Liquidity Ranking:
1. opel — zafira: avg_days 7,55 (count: 2.499)
2. opel — vivaro: avg_days 7,62 (count: 291)
3. honda — jazz: avg_days 7,63 (count: 274)
→ Khuyến nghị: ưu tiên gom hàng 3 dòng này vì bán nhanh,
  giảm rủi ro đọng vốn

## 6. Xe tồn kho lâu — Cần thận trọng
Top 3 model có avg_days cao nhất (từ Liquidity Ranking):
1. opel — zafira: avg_days 7,55 (count: 2.499)
2. opel — vivaro: avg_days 7,62 (count: 291)
3. honda — jazz: avg_days 7,63 (count: 274)
→ Khuyến nghị: tránh hoặc mua giá rất thấp để bù rủi ro

## 7. Cơ hội thu mua — Underpriced Alerts
- Tổng xe thỏa điều kiện: 18.531 xe
- Top cơ hội: chevrolet matiz (2005, 90.000km, 500€), volkswagen golf (2016, 125.000km, 500€), citroen andere (2016, 125.000km, 500€)
- Lưu ý: xe discount 95%+ cần kiểm tra kỹ thực tế —
  có thể có vấn đề ẩn không phản ánh trên listing

## 8. Tương quan mã lực và giá
- Correlation coefficient: 0,58 (tương quan thuận mức trung bình-khá)
- Khoảng PS phổ biến nhất: [100, 150) với 115.763 xe (27,8% tổng số xe)
- Nhận xét: mã lực không phải yếu tố quyết định duy nhất