import asyncio,json,uuid
from pathlib import Path
from fastapi.testclient import TestClient
from app.main import app,database

def test_pdf_analysis_and_isolation():
 ids=[];doc=None
 try:
  with TestClient(app) as a,TestClient(app) as b:
   for c in (a,b):
    r=c.post('/api/auth/register',json={'email':f'pdftest-{uuid.uuid4().hex}@example.test','password':'strong-local-test-password'});assert r.status_code==201;ids.append(uuid.UUID(r.json()['id']))
   kb=a.post('/api/knowledge/bases',json={'name':'Fixture'}).json()['id']
   r=a.post('/api/knowledge/bases/'+kb+'/documents',files={'file':('guide.pdf',(Path(__file__).parent / 'fixtures' / 'fictional-factory.pdf').read_bytes(),'application/pdf')});assert r.status_code==202;doc=r.json()['id']
   d=a.get('/api/knowledge/bases/'+kb+'/documents').json()[0];assert d['status']=='READY' and d['page_count']==1 and d['size_bytes']>0,d
   assert b.get('/api/knowledge/documents/'+doc+'/original').status_code==404
   original=a.get('/api/knowledge/documents/'+doc+'/original');assert original.status_code==200 and original.content.startswith(b'%PDF-')
   hits=a.get('/api/knowledge/bases/'+kb+'/search',params={'q':'cafeteria closing time'}).json();assert hits and hits[0]['page']==1
   c=a.post('/api/conversations').json()['id'];r=a.post('/api/conversations/'+c+'/stream',json={'content':'What time does the cafeteria close? Respond in English.','model':'qwen2.5:7b','knowledge_base_id':kb,'document_id':doc});assert r.status_code==200,r.text
   events=[json.loads(e[6:]) for e in r.text.split('\n\n') if e.startswith('data: ')];sources=next(e['sources'] for e in events if 'sources' in e);assert sources[0]['document_id']==doc and sources[0]['page']==1
   result=''.join(e.get('text','') for e in events);assert '6' in result,result
   assert a.delete('/api/knowledge/documents/'+doc).status_code==200;doc=None
 finally:
  async def clean():
   c=await database()
   try:
    for ident in ids:await c.execute('DELETE FROM jaydari_users WHERE id=$1',ident)
   finally:await c.close()
  if ids:asyncio.run(clean())
