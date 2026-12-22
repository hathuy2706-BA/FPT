# Template: Đặc Tả API Song Song (Request | Response) — IT BA

Dùng template này khi viết tài liệu đặc tả API trên Markdown hoặc làm đầu vào JSON cho script [gsheets_sbs_api_builder.py](../scripts/gsheets_sbs_api_builder.py) để xuất Google Sheets chuẩn Phần 2.

---

## A. Template Markdown (Dùng khi trình bày trong SRS / Tech Spec)

### Phần 1: Ma trận luồng theo từng nhóm SPDV *(Áp dụng cho luồng đa SPDV như Checkout)*

| Nhóm SPDV | Nền tảng & Route | API Khởi tạo & Context | Tham số tính giá đặc thù | PTTT thực tế | Trường riêng Customer | API Hoàn tất & Kích hoạt | Quy tắc BA & Khuyến nghị BE |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `<Internet / Camera / SA / Thiết bị khác>` | `<ECP v1 / Shop Vue3 / FCP v2>` | `<POST ...>` | `<contract_length_months / sku_id / addons>` | `<Online / COD / Tiền mặt>` | `<phone*, email, activation_method...>` | `<complete -> check-transaction>` | `<BR-01, BR-02...>` |

### Phần 2: Đặc tả chi tiết từng API (`Request | Response`)

> **Quy ước cột Field động:** Chỉ dùng `Field` nếu API không có object/array lồng nhau; chỉ mở `Field level 1`, `Field level 2`... đúng bằng độ sâu thực tế của vế đó.

#### `[<API-ID>] <METHOD> <endpoint> — <Tên ngắn> (<Nguồn>)`

**Request**
| Object | Field *(hoặc Field level 1 / 2...)* | Type | Required | Mô tả | JSON Mẫu |
| :--- | :--- | :--- | :---: | :--- | :--- |
| Header | `client-id` | string | Y | Mã kênh gọi API (VD: `'fptvn'`) | `{"key":"value"}` |
| Body | `field_a` | string | Y | Mô tả ngắn gọn điều kiện/enum | |

**Response**
| Object | Field *(hoặc Field level 1 / 2...)* | Type | Trạng thái | Mô tả | JSON Mẫu |
| :--- | :--- | :--- | :---: | :--- | :--- |
| Envelope | `success` | boolean | Hiện có | `true` nếu thành công | `{"success":true,"data":{}}` |
| data | `checkout_id` | string | Hiện có | Mã phiên checkout duy nhất | |

---

## B. Schema JSON Đầu Vào Cho `gsheets_sbs_api_builder.py`

Lưu ý:
- `req_rows` item: `[object, [field_lvl1, field_lvl2, ...], type, required ("Y"|"N"), description]`
- `res_rows` item: `[object, [field_lvl1, field_lvl2, ...], type, status, description]`
- Hợp lệ của `status`: `"Hiện có"`, `"Từ JS Bundle"`, `"Cần mở rộng"`, `"Bổ sung FCP"`, `"Bổ sung CMS"`, `"Đề xuất mới"`, `"Chờ làm rõ"`.

```json
{
  "sheets": [
    {
      "sheet_id": 925769748,
      "title": "5. API Checkout",
      "col_widths": [130, 155, 130, 100, 160, 210, 175, 110, 145, 155, 145, 140, 115, 130, 220, 210],
      "freeze_rows": 2,
      "banner": {
        "title": "ĐẶC TẢ CHI TIẾT API CHECKOUT THỰC TẾ TRÊN PROD THEO TỪNG NHÓM SPDV",
        "subtitle": "Ma trận luồng theo nhóm SPDV và đặc tả Request | Response song song."
      },
      "sections": [
        {
          "kind": "matrix",
          "heading": "PHẦN 1. MA TRẬN LUỒNG CHECKOUT THỰC TẾ TRÊN PROD THEO TỪNG LOẠI SPDV",
          "merges": [[1, 3], [3, 5], [5, 7], [7, 9], [9, 11], [11, 13], [13, 16]],
          "headers": ["Nhóm SPDV", "Nền tảng & Route", "", "API Khởi tạo", "", "Tham số tính giá", "", "PTTT thực tế", "", "Trường riêng Customer", "", "API Hoàn tất", "", "Quy tắc BA & Khuyến nghị Dev BE", "", ""],
          "rows": []
        },
        {
          "kind": "sbs_apis",
          "heading": "PHẦN 2. ĐẶC TẢ CHI TIẾT BỘ API CHECKOUT (REQUEST | RESPONSE SONG SONG)",
          "apis": [
            {
              "api_title": "[CK-01] POST /ecp/ordering/public/v1/checkout/create — Khởi tạo phiên Checkout (Prod)",
              "req_rows": [
                ["Header", ["client-id"], "string", "Y", "Mã kênh gọi API ('fptvn')"],
                ["bundles[]", ["bundle_code"], "string", "Y", "Slug/mã gói cần mua"],
                ["", ["products[]", "sku_id / quantity"], "integer", "N", "SKU sản phẩm chính và số lượng"]
              ],
              "res_rows": [
                ["Envelope", ["success / error / meta"], "mixed", "Hiện có", "Trạng thái xử lý và trace_id"],
                ["data", ["checkout_id"], "string", "Hiện có", "Mã phiên checkout duy nhất"],
                ["", ["token"], "string (JWT)", "Hiện có", "JWT X-Checkout-Token dùng cho các bước kế tiếp"]
              ],
              "req_json": "{\"bundles\":[{\"bundle_code\":\"camera-play-4-cloud\"}]}",
              "res_json": "{\"success\":true,\"data\":{\"checkout_id\":\"0000PFA2O7UO\",\"token\":\"<JWT>\"}}"
            }
          ]
        }
      ]
    }
  ]
}
```
