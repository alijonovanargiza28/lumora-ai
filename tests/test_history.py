import asyncio,uuid
from fastapi.testclient import TestClient
from app.main import app,database

def test_history_actions_are_owned():
 ids=[]
 try:
  with TestClient(app) as a, TestClient(app) as b:
   for client in (a,b):
    r=client.post('/api/auth/register',json={'email':f'test-{uuid.uuid4().hex}@example.test','password':'local-testing-password'});assert r.status_code==201;ids.append(uuid.UUID(r.json()['id']))
   cid=a.post('/api/conversations').json()['id']
   assert b.patch('/api/conversations/'+cid,json={'title':'Hijack','pinned':True}).status_code==404
   assert a.patch('/api/conversations/'+cid,json={'title':'Saved title','pinned':True}).status_code==200
   row=a.get('/api/conversations').json()[0];assert row['title']=='Saved title' and row['pinned'] is True
   assert a.patch('/api/conversations/'+cid,json={'title':'   '}).status_code==422
   assert a.patch('/api/conversations/'+cid,json={'pinned':False}).json()['pinned'] is False
 finally:
  async def clean():
   c=await database()
   try:
    for id in ids: await c.execute('DELETE FROM jaydari_users WHERE id=$1',id)
   finally: await c.close()
  if ids: asyncio.run(clean())
