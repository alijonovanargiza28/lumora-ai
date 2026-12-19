import asyncio,json,uuid
from fastapi.testclient import TestClient
from app.main import app,database

def test_grounded_chat_isolation_and_sources():
 ids=[];doc=None
 try:
  with TestClient(app) as a,TestClient(app) as b:
   for c in (a,b):
    r=c.post('/api/auth/register',json={'email':f'ragflow-{uuid.uuid4().hex}@example.test','password':'local-test-password'});assert r.status_code==201;ids.append(uuid.UUID(r.json()['id']))
   kb=a.post('/api/knowledge/bases',json={'name':'Fictional policy'}).json()['id']
   conv=a.post('/api/conversations').json()['id']
   own=b.post('/api/conversations').json()['id']
   assert b.post(f'/api/conversations/{own}/stream',json={'content':'What is the policy?','knowledge_base_id':kb,'model':'qwen2.5:0.5b'}).status_code==404
   r=a.post(f'/api/conversations/{conv}/stream',json={'content':'What is the policy?','knowledge_base_id':kb,'model':'qwen2.5:0.5b'});assert r.status_code==200 and 'could not find any indexed excerpts' in r.text
   r=a.post(f'/api/knowledge/bases/{kb}/documents',files={'file':('policy.txt',b'The fictional office closes every day at 6 PM.','text/plain')});assert r.status_code==202;doc=r.json()['id']
   docs=a.get(f'/api/knowledge/bases/{kb}/documents').json();assert docs[0]['status']=='READY',docs
   r=a.post(f'/api/conversations/{conv}/stream',json={'content':'When does the office close?','knowledge_base_id':kb,'model':'qwen2.5:0.5b'});assert r.status_code==200,r.text
   events=[json.loads(x[6:]) for x in r.text.split('\n\n') if x.startswith('data: ')]
   sources=next(e['sources'] for e in events if 'sources' in e);assert len(sources)>0 and sources[0]['filename']=='policy.txt' and '6 PM' in sources[0]['excerpt']
   assert any(e.get('done') for e in events) and any(e.get('text') for e in events)
   saved=a.get(f'/api/conversations/{conv}/messages').json();assert saved[-1]['sources'][0]['document_id']==doc
   assert a.delete(f'/api/knowledge/documents/{doc}').status_code==200;doc=None
   assert a.get(f'/api/conversations/{conv}/messages').json()[-1]['sources']==[]
 finally:
  async def clean():
   c=await database()
   try:
    for id in ids:await c.execute('DELETE FROM jaydari_users WHERE id=$1',id)
   finally:await c.close()
  if ids:asyncio.run(clean())
