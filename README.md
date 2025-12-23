# PaddleOCR API

OCR API สำหรับอ่านข้อความจากภาพและ PDF โดยใช้ PaddleOCR

## 🚀 การติดตั้ง

```bash
cd d:\pdf-ocr
pip install -r requirements.txt
```

## ▶️ การรัน

```bash
uvicorn main:app --reload --port 8000
```

- API: http://localhost:8000
- Swagger Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## 📖 API Specification

### POST /api/ocr

OCR สำหรับอ่านข้อความจากไฟล์ภาพหรือ PDF

#### Request

| Field | Type | Description |
|-------|------|-------------|
| `file` | `multipart/form-data` | ไฟล์ภาพหรือ PDF |

**Supported File Types:**
- Images: `.jpg`, `.jpeg`, `.png`, `.bmp`, `.webp`
- Documents: `.pdf`

**Max File Size:** 10MB

#### Response (Success)

```json
{
  "success": true,
  "data": {
    "is_pdf": false,
    "results": [
      {
        "input_path": "path/to/file",
        "page_index": 0,
        "rec_texts": ["ข้อความที่ 1", "ข้อความที่ 2"],
        "rec_scores": [0.98, 0.95],
        "rec_boxes": [[x1, y1, x2, y2], ...],
        "...": "..."
      }
    ]
  },
  "error": null
}
```

#### Response (Error)

```json
{
  "success": false,
  "data": null,
  "error": "Error message"
}
```

#### Status Codes

| Code | Description |
|------|-------------|
| `200` | สำเร็จ |
| `400` | ไฟล์ไม่ถูกต้อง (type/size) |
| `500` | Server error |

---

## 🧪 ตัวอย่างการใช้งาน

### cURL

```bash
# อ่านจากภาพ
curl -X POST -F "file=@image.jpg" http://localhost:8000/api/ocr

# อ่านจาก PDF
curl -X POST -F "file=@document.pdf" http://localhost:8000/api/ocr
```

### Python (requests)

```python
import requests

url = "http://localhost:8000/api/ocr"

# อ่านจากภาพ
with open("image.jpg", "rb") as f:
    response = requests.post(url, files={"file": f})
    result = response.json()
    print(result)

# ดึงเฉพาะข้อความ
if result["success"]:
    for page in result["data"]["results"]:
        for text in page.get("rec_texts", []):
            print(text)
```

### JavaScript (fetch)

```javascript
const formData = new FormData();
formData.append('file', fileInput.files[0]);

fetch('http://localhost:8000/api/ocr', {
  method: 'POST',
  body: formData
})
.then(res => res.json())
.then(data => {
  if (data.success) {
    data.data.results.forEach(page => {
      page.rec_texts?.forEach(text => console.log(text));
    });
  }
});
```

### HTML Form

```html
<form action="http://localhost:8000/api/ocr" method="POST" enctype="multipart/form-data">
  <input type="file" name="file" accept=".jpg,.jpeg,.png,.bmp,.webp,.pdf">
  <button type="submit">Upload & OCR</button>
</form>
```

---

## 📁 โครงสร้างโปรเจค

```
d:\pdf-ocr\
├── main.py                    # FastAPI app entry point
├── requirements.txt           # Dependencies
├── README.md                  # Documentation
├── controllers/
│   └── upload_controller.py   # POST /api/ocr endpoint
├── services/
│   ├── file_validator.py      # ตรวจสอบ file type/size
│   ├── temp_file_service.py   # จัดการ temp files
│   └── ocr_service.py         # PaddleOCR processing
└── utils/
    └── response_mapper.py     # JSON response formatting
```
