# usedcar_data — Used Car Market Analysis

## Mục đích dự án
Phân tích thị trường ô tô đã qua sử dụng tại Châu Âu (dữ liệu crawl năm 2016)
cho công ty NextDrive — nền tảng thu mua, định giá và phân phối xe cũ quy mô lớn.

Ba output chính cần đạt được:
1. Dữ liệu sạch (cleaned dataset) — loại bỏ nhiễu từ quá trình crawl
2. Dashboard tương tác — tra cứu khoảng giá an toàn theo brand/model/năm
3. Insight vận hành — xác định dòng xe thanh khoản cao để ưu tiên thu mua,
   dòng xe tồn kho lâu để né rủi ro đọng vốn

Xem chi tiết đề bài đầy đủ tại: docs/daubai_usedcar.md

---

## Workflow (BMAD Method)
Dự án này theo BMAD framework, thực hiện tuần tự 5 phase:

| Phase | Tên | Output |
|-------|-----|--------|
| 1 | Data Reconnaissance | notebooks/ — đọc schema thật, đánh giá mức độ bẩn |
| 2 | Data Brief & PRD | docs/data-brief.md, docs/prd.md |
| 3 | Architecture | docs/architecture.md — quyết định pipeline và tech stack |
| 4 | Build | src/ — clean script, feature engineering, dashboard |
| 5 | QA & Insight | reports/ — dashboard hoàn chỉnh, insight cuối |

---

## Cấu trúc thư mục

```
usedcar_data/
├── docs/                    # Tài liệu BMAD — đọc ở đây trước khi code bất cứ thứ gì
│   ├── daubai_usedcar.md    # Đề bài gốc: 10 câu hỏi chiến lược + data dictionary
│   ├── data-brief.md        # (Phase 2) Cleaning rules + KPI definitions
│   ├── prd.md               # (Phase 2) User stories cho dashboard
│   └── architecture.md      # (Phase 3) Quyết định tech stack + pipeline design
│
├── data/
│   ├── raw/                 # BẤT KHẢ XÂM PHẠM — không sửa, không ghi đè
│   │   └── Used_Car_Sales_dataset.csv   # Dataset gốc crawl từ sàn xe Đức 2016
│   └── processed/           # Output sau bước làm sạch (do src/clean_data.py tạo ra)
│       └── (cleaned.parquet sẽ xuất hiện sau Phase 4)
│
├── notebooks/               # Vùng thí nghiệm tự do — recon + EDA không chính thức
│   └── (01_recon.ipynb, 02_eda.ipynb sẽ tạo ở đây)
│
├── src/                     # Script chính thức, đã kiểm tra, sẵn sàng chạy lại
│   └── (clean_data.py, feature_engineering.py, eda_insights.py)
│
├── reports/                 # Output cuối cùng giao cho stakeholder
│   └── (dashboard + insight.md)
│
└── README.md                # File này
```

---

## Quy ước làm việc cho AI agents

- Mọi cleaning rule đều được định nghĩa thành văn bản trong `docs/data-brief.md`
  TRƯỚC khi viết bất kỳ dòng code nào — không tự đoán threshold
- `data/raw/` là read-only tuyệt đối — chỉ được đọc, không được ghi
- Mỗi script trong `src/` phải có docstring giải thích input/output và
  in ra số dòng bị loại theo từng rule (cleaning report)
- Ngôn ngữ code và comment trong src/: English
- Ngôn ngữ docs/: Tiếng Việt