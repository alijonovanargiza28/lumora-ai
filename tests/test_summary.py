import asyncio,uuid,io
from pypdf import PdfReader,PdfWriter
from pathlib import Path
from fastapi.testclient import TestClient
from app.main import app,database

def test_summary_all_chunks_and_isolation():
 ids=[];doc=None
 try:
  with TestClient(app) as a,TestClient(app) as b:
   for c in (a,b):
    r=c.post('/api/auth/register',json={'email':f'summary-{uuid.uuid4().hex}@example.test','password':'strong-local-test-password'});assert r.status_code==201;ids.append(uuid.UUID(r.json()['id']))
   kb=a.post('/api/knowledge/bases',json={'name':'Fictional PDF'}).json()['id']
   fixture=(Path(__file__).parent/'fixtures'/'fictional-factory.pdf').read_bytes()
   writer=PdfWriter()
   for _ in range(6): writer.add_page(PdfReader(io.BytesIO(fixture)).pages[0])
   output=io.BytesIO();writer.write(output);data=output.getvalue()
   r=a.post(f'/api/knowledge/bases/{kb}/documents',files={'file':('guide.pdf',data,'application/pdf')});assert r.status_code==202;doc=r.json()['id']
   assert b.post(f'/api/knowledge/documents/{doc}/summarize',json={'language':'English'}).status_code==404
   for language in ('English','Korean','Uzbek'):
    r=a.post(f'/api/knowledge/documents/{doc}/summarize',json={'language':language});assert r.status_code==200,r.text
    obj=r.json();assert obj['chunk_count']==len(obj['sources'])==6 and {s['page'] for s in obj['sources']}==set(range(1,7)) and obj['answer']
    print(language,repr(obj['answer']))
   assert a.delete(f'/api/knowledge/documents/{doc}').status_code==200;doc=None
 finally:
  async def clean():
   c=await database()
   try:
    for ident in ids:await c.execute('DELETE FROM jaydari_users WHERE id=$1',ident)
   finally:await c.close()
  if ids:asyncio.run(clean())
