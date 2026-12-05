from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from collections import Counter
import subprocess, re, json
app=FastAPI()
class Item(BaseModel):
    id:int
    title:str
    genre:str
class Rank(BaseModel):
    items:list[Item]
    genres:list[str]=[]
class Asset(BaseModel):
    asset:str
@app.get('/health')
def health(): return {'status':'ok'}
@app.post('/rank')
def rank(r:Rank):
    counts=Counter(r.genres)
    return sorted(r.items,key=lambda x:(-counts[x.genre],x.id))
@app.post('/process')
def process(a:Asset):
    if not re.fullmatch(r'[a-f0-9]{32}',a.asset): raise HTTPException(422,'invalid asset')
    path='/media/'+a.asset
    try:
        data=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',path],timeout=10))
        streams=data['streams']; video=any(x['codec_type']=='video' and not x.get('disposition',{}).get('attached_pic') for x in streams)
        if not video:
            if 'mp3' not in data['format']['format_name'].split(','): raise ValueError('MP3 required')
            return {'duration':data['format'].get('duration'),'kind':'audio'}
        if 'mp4' not in data['format']['format_name'].split(','): raise ValueError('MP4 required')
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',path,'-frames:v','1',path+'.jpg'],check=True,timeout=15)
        return {'duration':data['format'].get('duration'),'thumbnail':a.asset+'.jpg','kind':'video'}
    except Exception: raise HTTPException(422,'invalid media or processing failed')

class ViewingRow(BaseModel):
    title:str
    user_id:int
    seconds:int
    duration:float
class ViewingData(BaseModel):
    rows:list[ViewingRow]
@app.post('/analytics')
def analytics(data:ViewingData):
    rows=data.rows
    known=[r for r in rows if r.duration>0]
    titles={}
    for r in rows:
        t=titles.setdefault(r.title,{'title':r.title,'views':0,'seconds':0})
        t['views']+=1; t['seconds']+=r.seconds
    return {'views':len(rows),'unique':len({r.user_id for r in rows}),'minutes':round(sum(r.seconds for r in rows)/60,2),'completion':round(100*sum(r.seconds>=r.duration*.9 for r in known)/len(known)) if known else None,'titles':sorted(titles.values(),key=lambda t:-t['seconds'])}
