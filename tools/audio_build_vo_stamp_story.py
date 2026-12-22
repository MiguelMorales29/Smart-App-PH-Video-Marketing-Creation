import json, subprocess, numpy as np, re
SR=48000; TEMPO=1.07
N='/home/user/work/raw/vo_narrator.wav'; S='/home/user/work/raw/vo_skit.wav'
asr={'n':json.load(open('/home/user/work/asr/vo_narrator.wav.json')),'s':json.load(open('/home/user/work/asr/vo_skit.wav.json'))}
def load(p,tempo=1.0):
    af=['-af',f'atempo={tempo}'] if tempo!=1.0 else []
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,*af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).copy()
A={'n':load(N,TEMPO),'s':load(S)}
T={'n':TEMPO,'s':1.0}
# (id, src, start, end, speaker, beat, gap_before, text)
SEG=[
('L01','n',0.00,1.45,'narrator','B01',0.15,"Dalawang libreng stamp agad?"),
('L02','n',1.70,5.38,'narrator','B02',0.12,"Hindi 'yan bait. Psychology 'yan, at gumagana."),
('L03','n',5.80,8.58,'narrator','B03',0.22,"Sa dulo, ipapakita ko kung paano 'to gamitin sa tindahan mo."),
('L04','n',9.30,11.75,'narrator','B04',0.30,"2006, isang car wash sa America."),
('L05','n',12.22,14.84,'narrator','B04',0.18,"Tatlong daang customer, binigyan ng loyalty card."),
('L06','n',15.12,17.36,'narrator','B05',0.25,"Kalahati: walong blankong stamp."),
('L07','n',17.56,20.64,'narrator','B05',0.15,"Kalahati: sampu, pero may dalawa na agad."),
('L08','n',20.86,22.90,'narrator','B05',0.15,"Pareho lang: walong hugas pa rin."),
('L09','n',23.30,26.18,'narrator','B06',0.25,"Sa unang card, 19% lang ang nakatapos."),
('L10','n',26.44,30.18,'narrator','B06',0.15,"Sa may libreng dalawa, 34%. Halos doble!"),
('L11','n',30.50,36.30,'narrator','B07',0.25,"Kapag pakiramdam mo nagsimula ka na, gusto mo nang tapusin. Endowed progress ang tawag d'yan."),
('L12','n',36.58,38.68,'narrator','B08',0.25,"Ngayon, dalhin natin sa kanto."),
('L13','s',0.00,3.22,'bea','B09',0.30,"Ate Joy! Siyam na stamp na 'ko! Isa na lang, libre na!"),
('L14','s',3.70,5.68,'joy','B09',0.12,"O sige, asan ang card mo?"),
('L15','s',7.25,13.65,'bea','B09',0.20,"Nasa... bulsa ng pantalon ko. Na nilabhan ni Mama."),
('L16','s',13.94,17.80,'joy','B09',0.10,"Balik ka sa zero, anak."),
('L17','n',39.20,42.44,'narrator','B10',0.30,"Ganyan ang papel: nawawala, nababasa, napepeke."),
('L18','n',42.74,46.26,'narrator','B11',0.25,"Sa Smart App PH, nasa phone na ng suki ang stamp card."),
('L19','n',46.42,49.14,'narrator','B11',0.12,"Pwede mo silang bigyan ng welcome stamp pag nag-join sila."),
('L20','n',49.38,51.14,'narrator','B11',0.12,"'Yung trick kanina, built-in na."),
('L21','n',51.46,55.28,'narrator','B12',0.22,"Bawat order, may stamp, at sasabihin pa ng phone nila: isa na lang."),
('L22','s',23.95,26.00,'bea','B13',0.30,"Ate Joy! Ten out of ten na!"),
('L23','s',26.62,29.35,'joy','B13',0.10,"Libre na ang latte mo, suki."),
('L24','n',55.56,60.22,'narrator','B14',0.30,"At ikaw, kita mo kung sino'ng malapit na sa reward, at sino'ng matagal nang hindi bumabalik."),
('L25','n',60.54,62.40,'narrator','B15',0.25,"Gusto mo ng ganitong stamp card sa tindahan mo?"),
('L26','n',62.60,65.24,'narrator','B15',0.12,"I-comment ang SMART APP at isesend namin ang link."),
# removed Dec 22 (no 14-days-free mention): ('L27','n',65.42,67.40,'narrator','B15',0.12,"Libre ang first 14 days."),
]
out=[]; t=0.0; lines=[]
def fade(x,n=240):
    x=x.copy(); n=min(n,len(x)//2); r=np.linspace(0,1,n); x[:n]*=r; x[-n:]*=r[::-1]; return x
for sid,src,s0,s1,spk,beat,gap,text in SEG:
    t+=gap; tp=T[src]
    a=A[src][int(s0/tp*SR):int(s1/tp*SR)]
    out.append(np.zeros(int(gap*SR),np.float32)); out.append(fade(a))
    seg_start=t; dur=len(a)/SR
    # whisper words inside window
    ws=[w for seg in asr[src] for w in seg['words'] if w['start']>=s0-0.05 and w['end']<=s1+0.05]
    words=text.split()
    if len(ws)==len(words):
        tim=[((w['start']-s0)/tp,(w['end']-s0)/tp) for w in ws]
    else:
        a0=((ws[0]['start'] if ws else s0)-s0)/tp; a1=((ws[-1]['end'] if ws else s1)-s0)/tp
        L=[len(re.sub(r'\W','',w))+1 for w in words]; tot=sum(L); acc=0; tim=[]
        for l in L:
            tim.append((a0+(a1-a0)*acc/tot, a0+(a1-a0)*(acc+l)/tot)); acc+=l
    wl=[{'w':w,'start':round(seg_start+max(0,b0),3),'end':round(seg_start+min(dur,b1),3)} for w,(b0,b1) in zip(words,tim)]
    lines.append({'id':sid,'speaker':spk,'beat':beat,'text':text,'start':round(seg_start+max(0,tim[0][0]),3),'end':round(seg_start+min(dur,tim[-1][1]),3),'segStart':round(seg_start,3),'segEnd':round(seg_start+dur,3),'words':wl,'matched':len(ws)==len(words)})
    t+=dur
t+=1.4  # loop-end tail
out.append(np.zeros(int(1.4*SR),np.float32))
y=np.concatenate(out); y=y/max(1e-6,np.abs(y).max())*0.89
import wave
pcm=(y*32767).astype(np.int16)
with wave.open('/home/user/work/audio/vo.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
json.dump({'total':round(t,3),'lines':lines},open('/home/user/work/audio/vo_lines.json','w'),ensure_ascii=False,indent=1)
print('total',round(t,2))
for l in lines: print(l['id'],l['beat'],l['speaker'],l['segStart'],l['segEnd'],'match' if l['matched'] else 'prop',l['text'][:40])
