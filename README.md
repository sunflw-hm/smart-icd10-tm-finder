# Smart ICD-10-TM Finder (prototype)

## Deploy on Streamlit Community Cloud
1. Create a new **public** GitHub repository.
2. Upload `app.py` and `requirements.txt` to the repository root.
3. In Streamlit Community Cloud choose **Deploy a public app from GitHub**.
4. Select the repository, branch `main`, and file path `app.py`.
5. Deploy.

## Important limitations
- This prototype searches selectable text extracted from uploaded PDFs.
- Scanned/image-only PDFs require OCR and are not searchable in this version.
- Uploaded files are held only in the current app session; they are not stored permanently.
- This is not an official ICD-10-TM master database. Do not use search output alone to assign clinical codes.
- Before public/clinical use, add authenticated administrator upload, persistent private document storage, OCR, official ICD-10-TM source data, and validation.
