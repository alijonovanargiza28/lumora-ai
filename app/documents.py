"""Document extraction primitives; not yet exposed as an upload endpoint."""
from __future__ import annotations
import csv
import io
import zipfile
from pathlib import PurePath
from pypdf import PdfReader
from docx import Document
from openpyxl import load_workbook

MAX_UPLOAD_BYTES = 20 * 1024 * 1024
MAX_EXPANDED_BYTES = 100 * 1024 * 1024
SUPPORTED = {'.pdf', '.docx', '.txt', '.md', '.csv', '.xlsx'}

class ExtractionError(ValueError): pass

def extract_document(filename: str, content: bytes) -> list[dict]:
    extension = PurePath(filename).suffix.lower()
    if extension not in SUPPORTED: raise ExtractionError('Unsupported file type')
    if not content or len(content) > MAX_UPLOAD_BYTES: raise ExtractionError('File is empty or exceeds the upload limit')
    if extension == '.pdf':
        if not content.startswith(b'%PDF-'): raise ExtractionError('Invalid PDF signature')
        try:
            reader = PdfReader(io.BytesIO(content))
            if reader.is_encrypted: raise ExtractionError('Encrypted PDFs are not supported')
            pages = [{'page': i + 1, 'text': page.extract_text().strip()} for i,page in enumerate(reader.pages)]
        except ExtractionError: raise
        except Exception as exc: raise ExtractionError('Unable to read PDF') from exc
        if not any(p['text'] for p in pages): raise ExtractionError('No text found; scanned PDFs require OCR')
        return [page for page in pages if page['text']]
    if extension in {'.docx', '.xlsx'}:
        if not content.startswith(b'PK\x03\x04'): raise ExtractionError('Invalid Office file signature')
        try:
            with zipfile.ZipFile(io.BytesIO(content)) as z:
                if sum(i.file_size for i in z.infolist()) > MAX_EXPANDED_BYTES: raise ExtractionError('Office file exceeds expanded size limit')
                names=set(z.namelist())
                required='word/document.xml' if extension=='.docx' else 'xl/workbook.xml'
                if required not in names: raise ExtractionError('Office file does not match its extension')
            if extension == '.docx':
                doc=Document(io.BytesIO(content)); text='\n'.join(p.text for p in doc.paragraphs if p.text.strip())
                for table in doc.tables:
                    text+='\n'+'\n'.join('\t'.join(cell.text for cell in row.cells) for row in table.rows)
                parts=[{'page':None,'section':None,'text':text.strip()}]
            else:
                book=load_workbook(io.BytesIO(content),read_only=True,data_only=True)
                try: parts=[{'page':None,'section':sheet.title,'text':'\n'.join('\t'.join(str(v) if v is not None else '' for v in row) for row in sheet.iter_rows(values_only=True)).strip()} for sheet in book.worksheets]
                finally: book.close()
        except ExtractionError: raise
        except Exception as exc: raise ExtractionError('Unable to read Office file') from exc
        parts=[p for p in parts if p['text']]
        if not parts: raise ExtractionError('No text found in document')
        return parts
    try: text=content.decode('utf-8-sig')
    except UnicodeDecodeError as exc: raise ExtractionError('Text documents must use UTF-8') from exc
    if '\x00' in text: raise ExtractionError('Invalid text file')
    if extension=='.csv':
        try: text='\n'.join('\t'.join(row) for row in csv.reader(io.StringIO(text)))
        except csv.Error as exc: raise ExtractionError('Unable to read CSV') from exc
    text=text.strip()
    if not text: raise ExtractionError('No text found in document')
    return [{'page':None,'section':None,'text':text}]
