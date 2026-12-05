from fastapi.testclient import TestClient
from main import app
c=TestClient(app)
def test_rank():
    items=[{'id':1,'title':'A','genre':'Drama'},{'id':2,'title':'B','genre':'Sci-Fi'}]
    assert c.post('/rank',json={'items':items,'genres':['Sci-Fi']}).json()[0]['id']==2
    assert c.post('/rank',json={'items':items}).json()[0]['id']==1
def test_invalid(): assert c.post('/process',json={'asset':'../bad'}).status_code==422
