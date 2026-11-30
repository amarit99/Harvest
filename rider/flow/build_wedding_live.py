import subprocess, json
def run(a): subprocess.run(a, check=True)
CROP="crop=620:1100:50:30,"
# (kind, src, start, dur, crop, mood, subs[(who,text,a,b)], pops[(text,a,b,color)], vo[(file,at)])
S=[
 ("clip","W01",0,9.5,False,"tense",[],[("ไปส่งข้าวงานแต่งแฟนเก่า",0,9.5,"&H003DC8FF")],[("v1",0.2)]),
 ("clip","W02",0,7.0,True,"tense",[("K","ไรเดอร์เข้าประตูหน้าไม่ได้… ไปส่งประตูหลังโน่น",0.3,6.5)],[],[]),
 ("clip","W03",0,6.0,True,"tense",[("P","ไม่รู้จักค่ะ… แค่คนส่งของ",0.3,5.5)],[],[]),
 ("clip","W04",0,8.0,False,"tense",[("K","ทิป… ก้มเก็บเอาเองนะ",1.0,4.0)],[],[("k1",1.0)]),
 ("card","หนึ่งชั่วโมงต่อมา",0,1.8,False,"none",[],[],[]),
 ("clip","W05",0,7.0,False,"triumph",[],[("ท่านประธาน?!",0.6,7.0,"&H003DC8FF")],[("v2",0.6)]),
 ("card","สามเดือนก่อน",0,1.8,False,"none",[],[],[]),
 ("clip","W06",0,8.0,False,"sad",[("P","ฉันจะแต่งงานกับคนที่มีอนาคต… ไม่ใช่คนส่งข้าว",0.3,7.5)],[],[]),
 ("clip","W07",0,7.0,False,"sad",[("M","คุณยายยกโรงแรมนี้ให้คุณคนเดียวค่ะ",0.3,6.5)],[("โรงแรม 5 ดาว · มรดกจากยาย",1.0,7.0,"&H003DC8FF")],[]),
 ("clip","W08",1.5,7.0,False,"sad",[],[],[("v3",0.5)]),
 ("clip","W09",0,7.0,False,"tense",[],[],[("v4",0.5)]),
 ("clip","W10",0,8.0,False,"tense",[("N","เหรียญพวกนี้… เก็บไว้จ่ายค่าห้องจัดเลี้ยงเถอะครับ",0.3,7.5)],[],[]),
 ("clip","W11",0.6,6.5,False,"triumph",[("M","ท่านประธานคะ… ขอโทษที่มาช้าค่ะ",0.3,6.0)],[("ท่านประธาน",0.5,6.5,"&H003DC8FF")],[]),
 ("clip","W12",0,8.0,False,"triumph",[("P","นัท…? โรงแรมนี้… เป็นของเธอเหรอ",1.5,7.5)],[],[]),
 ("clip","W13",0.7,8.5,False,"triumph",[("M","คุณกันต์คะ… คุณเป็นแค่พนักงานขายแพ็กเกจงานแต่งของเรา ไม่ใช่ทายาทโรงแรมนะคะ",0.3,8.0)],[("เซลส์ ไม่ใช่ทายาท!",3.0,8.5,"&H004B5AFF")],[]),
 ("clip","W14",0,8.0,True,"sad",[("K","ท่านประธาน… ผมขอโทษ อย่าไล่ผมออกเลยครับ",0.3,7.5)],[],[]),
 ("clip","W15",1.45,8.5,False,"sad",[("N","งานคืนนี้ผมไม่คิดเงิน… ถือเป็นของขวัญจากไรเดอร์คนหนึ่ง",0.3,8.0)],[],[]),
 ("clip","W17",0,9.5,False,"light",[],[],[("v5",0.4),("v6",5.0)]),
]
VOT={"v1":"ออร์เดอร์สุดท้ายของวัน… คืองานแต่งของแฟนผมเอง","v2":"ผู้หญิงที่ทุกคนในงานเกรงใจ… ก้มหัวให้ไรเดอร์คนนี้","v3":"ผมยังไม่บอกใคร… ผมอยากรู้ว่าคนรอบตัว มองไรเดอร์คนหนึ่งยังไง","v4":"สามเดือนต่อมา ออร์เดอร์หนึ่งพาผมกลับมาที่โรงแรมนี้… โรงแรมของผมเอง","v5":"ผมไม่ได้อยากให้ใครคุกเข่า… ผมแค่อยากรู้ว่าใครจริงใจ","v6":"และคืนนั้น… ผมได้คำตอบแล้ว"}
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
files=[];t=0;starts=[]
for i,(k,src,st,d,crop,*_) in enumerate(S):
    starts.append(t); out=f"seg_{i:02d}.mp4"; files.append(out)
    if k=="card":
        run(["ffmpeg","-nostdin","-y","-loglevel","error","-f","lavfi","-i",f"color=c=black:s=1080x1920:r=30:d={d}","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t",str(d),"-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k",out])
    else:
        vf=(CROP if crop else "")+"scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p"
        run(["ffmpeg","-nostdin","-y","-loglevel","error","-ss",str(st),"-t",str(d),"-i",f"{src}.mp4","-vf",vf,"-af",f"aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.05,afade=t=out:st={d-0.15}:d=0.15","-c:v","libx264","-preset","veryfast","-crf","16","-c:a","aac","-b:a","192k",out])
    t+=d
TOTAL=t
open("list.txt","w").write("".join(f"file '{f}'\n" for f in files))
run(["ffmpeg","-nostdin","-y","-loglevel","error","-f","concat","-safe","0","-i","list.txt","-c","copy","base.mp4"])
# ASS
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
head="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: N,Kanit SemiBold,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,5,2,2,70,70,300,1
Style: K,Kanit SemiBold,66,&H00FFD08A,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,5,2,2,70,70,300,1
Style: P,Kanit SemiBold,66,&H00C8A0FF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,5,2,2,70,70,300,1
Style: M,Kanit SemiBold,66,&H0080E8FF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,5,2,2,70,70,300,1
Style: V,Kanit SemiBold,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,1,0,0,100,100,0,0,1,5,2,2,70,70,300,1
Style: POP,Kanit ExtraBold,96,&H003DC8FF,&H00FFFFFF,&H00101010,&H00000000,0,0,0,0,100,100,0,0,1,9,0,8,50,50,230,1
Style: C,Kanit ExtraBold,130,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,6,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[];vo=[]
for i,(k,src,st,d,crop,mood,subs,pops,vos) in enumerate(S):
    s0=starts[i]
    if k=="card": ev.append(f"Dialogue: 0,{ts(s0+0.05)},{ts(s0+d)},C,,0,0,0,,{{\\fad(120,150)}}{src}")
    for who,txt,a,b in subs: ev.append(f"Dialogue: 0,{ts(s0+a)},{ts(s0+b)},{who},,0,0,0,,{txt}")
    for txt,a,b,col in pops: ev.append(f"Dialogue: 1,{ts(s0+a)},{ts(s0+b)},POP,,0,0,0,,{{\\c{col}\\fad(150,150)\\fscx70\\fscy70\\t(0,200,\\fscx105\\fscy105)\\t(200,320,\\fscx100\\fscy100)}}{txt}")
    for f,at in vos:
        L=dur(f"vo/{f}.mp3"); vo.append((f"vo/{f}.mp3",s0+at))
        if f in VOT: ev.append(f"Dialogue: 0,{ts(s0+at)},{ts(min(s0+at+L+0.3,s0+d))},V,,0,0,0,,{VOT[f]}")
ev.append(f"Dialogue: 1,{ts(TOTAL-1.8)},{ts(TOTAL)},POP,,0,0,0,,{{\\c&H00FFFFFF\\fad(200,0)}}— จบ —")
open("subs.ass","w").write(head+"\n".join(ev)+"\n")
# audio: base audio + vo (ducking base) + music bed
moods=[]
for i,s in enumerate(S):
    m=s[5]
    if moods and moods[-1][0]==m: moods[-1][2]+=s[3]
    else: moods.append([m,starts[i],s[3]])
ins=["-i","base.mp4"];parts=["[0:a]aresample=48000,volume=1.0[ba]"];mlab=[];N=[1]
def nxt():
    N[0]+=1; return N[0]-1
A="/home/user/Harvest/rider/assets/audio"
for m,s,d in moods:
    if m=="none": continue
    idx=nxt(); ins+=["-stream_loop","-1","-i",f"{A}/music_{m}.mp3"]; ms=int(s*1000)
    parts.append(f"[{idx}]atrim=0:{d+0.5},aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.4,afade=t=out:st={max(d-0.2,0)}:d=0.7,volume=0.10,adelay={ms}|{ms}[m{idx}]"); mlab.append(f"[m{idx}]")
vlab=[]
for f,at in vo:
    idx=nxt(); ins+=["-i",f]; ms=int(at*1000)
    parts.append(f"[{idx}]aresample=48000,aformat=channel_layouts=stereo,volume=1.6,adelay={ms}|{ms}[v{idx}]"); vlab.append(f"[v{idx}]")
for c in [i for i,s in enumerate(S) if s[0]=="card"]:
    idx=nxt(); ins+=["-i",f"{A}/sfx_hit.mp3"]; ms=int(starts[c]*1000)
    parts.append(f"[{idx}]aresample=48000,aformat=channel_layouts=stereo,volume=0.7,adelay={ms}|{ms}[h{idx}]"); mlab.append(f"[h{idx}]")
fc=";".join(parts)+";"+"".join(vlab)+f"amix={len(vlab)}:normalize=0,apad[vo];[vo]asplit[vo1][vo2];[ba]"+"".join(mlab)+f"amix={len(mlab)+1}:normalize=0,apad[bg];[bg][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck];[duck][vo2]amix=2:normalize=0,alimiter=limit=0.95[a]"
run(["ffmpeg","-nostdin","-y","-loglevel","error",*ins,"-filter_complex",fc,"-map","[a]","-t",str(TOTAL),"mix.wav"])
run(["ffmpeg","-nostdin","-y","-loglevel","error","-i","base.mp4","-i","mix.wav","-map","0:v","-map","1:a","-vf","ass=subs.ass","-c:v","libx264","-preset","fast","-crf","20","-maxrate","8M","-bufsize","16M","-c:a","aac","-b:a","192k","-movflags","+faststart","Wedding_Live.mp4"])
print("total",TOTAL)
