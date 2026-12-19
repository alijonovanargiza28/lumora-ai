import io
import pytest
from docx import Document
from openpyxl import Workbook
from app.documents import extract_document, ExtractionError

def test_text_csv_and_signature_validation():
 assert extract_document('note.md',b'# Hello')[0]['text']=='# Hello'
 assert extract_document('table.csv',b'first,second\na,b')[0]['text']=='first\tsecond\na\tb'
 for name,data in [('fake.pdf',b'not pdf'),('fake.docx',b'not zip'),('bad.txt',b'\x00')]:
  with pytest.raises(ExtractionError): extract_document(name,data)

def test_office_extraction():
 doc=Document(); doc.add_paragraph('Policy text'); f=io.BytesIO(); doc.save(f)
 assert 'Policy text' in extract_document('policy.docx',f.getvalue())[0]['text']
 book=Workbook(); book.active.title='Data'; book.active.append(['Item','Value']); book.active.append(['A',42]); f=io.BytesIO(); book.save(f)
 result=extract_document('data.xlsx',f.getvalue()); assert result[0]['section']=='Data' and '42' in result[0]['text']
