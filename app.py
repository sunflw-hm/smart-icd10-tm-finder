import streamlit as st
from pypdf import PdfReader
import re
from io import BytesIO

st.set_page_config(page_title="Smart ICD-10-TM Finder", page_icon="🔎", layout="wide")

st.title("🔎 Smart ICD-10-TM Finder")
st.caption("ค้นหาข้อมูลจากเอกสาร PDF ที่ผู้ดูแลนำเข้ามา พร้อมอ้างอิงชื่อไฟล์และเลขหน้า")

st.info(
    "ต้นแบบนี้ค้นหาจากข้อความที่อ่านได้ใน PDF เท่านั้น "
    "ยังไม่ใช่ฐานรหัส ICD-10-TM ฉบับทางการ และไม่ควรใช้ยืนยันรหัสเพื่อการลงรหัสจริง "
    "หากไม่พบข้อความ ระบบจะไม่เดารหัสขึ้นเอง"
)

with st.sidebar:
    st.header("📚 เอกสาร PDF")
    uploads = st.file_uploader(
        "เลือกไฟล์ PDF (เลือกได้หลายไฟล์)",
        type=["pdf"],
        accept_multiple_files=True,
        help="PDF ที่เป็นภาพสแกนอาจค้นหาไม่พบ เพราะต้นแบบนี้ยังไม่มี OCR"
    )
    st.caption("หมายเหตุ: ไฟล์ที่อัปโหลดในต้นแบบนี้อยู่ในเซสชันปัจจุบัน ไม่ได้จัดเก็บถาวร")

@st.cache_data(show_spinner=False)
def extract_pdf(file_bytes, filename):
    reader = PdfReader(BytesIO(file_bytes))
    pages = []
    for page_no, page in enumerate(reader.pages, start=1):
        try:
            txt = page.extract_text() or ""
        except Exception:
            txt = ""
        if txt.strip():
            pages.append({"file": filename, "page": page_no, "text": txt})
    return pages

all_pages = []
if uploads:
    with st.spinner("กำลังอ่านข้อความจาก PDF..."):
        for uploaded in uploads:
            try:
                all_pages.extend(extract_pdf(uploaded.getvalue(), uploaded.name))
            except Exception as e:
                st.error(f"อ่านไฟล์ {uploaded.name} ไม่สำเร็จ: {e}")

st.subheader("💬 ค้นหาชื่อโรค รหัสโรค หรือคำในเอกสาร")
query = st.text_input(
    "พิมพ์คำค้น",
    placeholder="เช่น เบาหวาน, diabetes, หรือรหัสที่ต้องการค้นหา"
)

if uploads:
    st.caption(f"เลือกเอกสาร {len(uploads)} ไฟล์ · อ่านข้อความได้ {len(all_pages)} หน้า")
else:
    st.warning("กรุณาอัปโหลด PDF จากแถบด้านซ้ายก่อนเริ่มค้นหา")

if query.strip():
    terms = [t for t in re.split(r"\s+", query.strip().lower()) if t]
    results = []
    for item in all_pages:
        text = item["text"]
        lower = text.lower()
        score = sum(lower.count(term) for term in terms)
        if score:
            results.append((score, item))
    results.sort(key=lambda x: x[0], reverse=True)

    if results:
        st.success(f"พบข้อความที่เกี่ยวข้อง {len(results)} หน้า")
        for score, item in results[:20]:
            with st.expander(f"{item['file']} · หน้า {item['page']} · ความเกี่ยวข้อง {score}", expanded=(len(results) == 1)):
                snippet = item["text"].strip()
                if len(snippet) > 3500:
                    snippet = snippet[:3500] + "\n…"
                st.write(snippet)
                st.caption(f"แหล่งอ้างอิง: {item['file']} หน้า {item['page']}")
    else:
        st.warning("ไม่พบคำค้นนี้ในข้อความที่อ่านได้จาก PDF ระบบจะไม่คาดเดารหัสโรคให้")
        st.caption("หาก PDF เป็นภาพสแกน ต้องใช้ OCR หรือไฟล์ข้อความที่ค้นหาได้")

st.divider()
st.caption("ต้นแบบสำหรับทดสอบการค้นเอกสาร · ต้องตรวจสอบรหัสกับบัญชี ICD-10-TM ฉบับทางการก่อนใช้งานจริง")
