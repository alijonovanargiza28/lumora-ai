import asyncio,uuid
from fastapi.testclient import TestClient
from app.main import app,database

def test_local_chat_and_isolation():
 a='test-'+uuid.uuid4().hex+'@example.test'; b='test-'+uuid.uuid4().hex+'@example.test'; ids=[]
 try:
  with TestClient(app) as c1, TestClient(app) as c2:
   assert c1.get('/api/conversations').status_code==401
   r=c1.post('/api/auth/register',json={'email':a,'password':'strong-local-test-password'}); assert r.status_code==201,r.text; ids.append(uuid.UUID(r.json()['id']))
   r=c2.post('/api/auth/register',json={'email':b,'password':'strong-local-test-password'}); assert r.status_code==201,r.text; ids.append(uuid.UUID(r.json()['id']))
   conv=c1.post('/api/conversations').json()['id']
   assert c2.get('/api/conversations/'+conv+'/messages').status_code==404
   r=c1.post('/api/conversations/'+conv+'/stream',json={'content':'Reply with one word: hello.'}); assert r.status_code==200,r.text
   assert '"text"' in r.text and '"done": true' in r.text,r.text
   messages=c1.get('/api/conversations/'+conv+'/messages').json(); assert len(messages)==2 and messages[1]['content']
   assert c1.post('/api/auth/logout').status_code==200
   assert c1.get('/api/conversations').status_code==401
   assert c1.post('/api/auth/login',json={'email':a,'password':'wrong-password'}).status_code==401
   assert c1.post('/api/auth/login',json={'email':a,'password':'strong-local-test-password'}).status_code==200
 finally:
  async def clean():
   c=await database()
   try:
    for id in ids: await c.execute('DELETE FROM jaydari_users WHERE id=$1',id)
   finally: await c.close()
  if ids: asyncio.run(clean())
