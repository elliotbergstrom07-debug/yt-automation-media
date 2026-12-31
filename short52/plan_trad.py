import json
raw="You@0.00 cut@0.22 down@0.54 my@0.82 TREE!@1.06 It@1.78 was@1.86 blocking@1.96 my@2.32 lake@2.54 view.@2.84 My@3.56 grandfather@3.74 planted@4.32 it!@4.78 I@5.26 told@5.46 you@5.70 no.@5.98 TWICE!@6.56 The@7.30 branches@7.52 hung@7.84 over@8.16 MY@8.40 deck.@8.54 Then@9.22 cut@9.42 the@9.76 BRANCHES!@10.00 Relax.@11.64 It's@12.66 a@12.94 tree.@13.08 Send@13.76 me@13.96 the@14.10 bill.@14.24 In@14.78 Washington@14.84 state,@15.26 he@16.00 could@16.10 trim@16.26 every@16.50 branch@17.00 at@17.34 his@17.54 line.@17.68 But@18.20 the@18.28 trunk@18.44 was@18.76 HERS.@19.16 So@19.88 a@19.98 jury@20.14 prices@20.32 the@20.80 damage:@21.00 $17,000@21.74 And@23.18 since@23.36 he@23.58 KNEW@23.82 it@24.18 was@24.46 hers,@24.62 the@25.18 law@25.28 TRIPLES@25.50 it.@26.02 $51,000@26.50 for@27.60 a@27.94 VIEW.@28.14 And@28.40 right@28.78 in@29.04 that@29.20 view,@29.34 she@29.96 just@30.12 planted@30.30 TWO@30.60 more.@30.92".split()
o=[(round(float(z.split('@')[1])+(.45 if float(z.split('@')[1])>25.16 else 0),2),z.split('@')[0]) for z in raw];D=31.85
S=lambda t,**k:dict(t=t,**k)
shots=[S(0,klipp='brak.mp4',**{'in':.15},blixt=0),
S(1.74,klipp='brak.mp4',**{'in':1.35},zoom=1.5,mitt=[.74,.27],fart=.58),
S(3.52,bild='stubbe.png',zoom=[2.1,2.6],mitt=[.8,.28],whoosh=0),
S(5.2,bild='ilska.png',zoom=[1.0,1.18],fran=[.5,.5],till=[.5,.45]),
S(6.52,bild='ilska.png',zoom=[1.75,1.95],mitt=[.53,.28]),
S(7.28,bild='trad.png',zoom=[1.0,1.12],fran=[.62,.5],till=[.84,.5],whoosh=1),
S(9.18,klipp='brak.mp4',**{'in':3.0},fart=.72),
S(10.62,klipp='smil.mp4',**{'in':0},zoom=1.25,mitt=[.36,.4]),
S(12.62,klipp='smil.mp4',**{'in':2.0},zoom=1.15,mitt=[.4,.4]),
S(13.72,klipp='brak.mp4',**{'in':3.3},fart=.68,zoom=1.5,mitt=[.42,.4]),
S(14.76,bild='stubbe.png',zoom=[1.0,1.25],fran=[.5,.5],till=[.35,.35],whoosh=1),
S(15.98,bild='trad.png',zoom=[1.7,1.5],fran=[.64,.25],till=[.74,.3]),
S(18.16,klipp='brak.mp4',**{'in':.5},zoom=1.35,mitt=[.4,.62],fart=.9),
S(19.86,bild='chock.png',zoom=[1.3,1.6],fran=[.5,.8],till=[.5,.72]),
S(23.16,klipp='smil.mp4',**{'in':2.5},fart=.85),
S(24.6,bild='smil.png',zoom=[2.3,2.7],mitt=[.4,.28]),
S(25.6,bild='brak.png',zoom=[1.6,1.7],mitt=[.5,.72],rader=[["WASHINGTON LAW",66,"svart"],["RCW 64.12.030",92,"svart"],"-",["CUTTING DOWN",74,"svart"],["SOMEONE ELSE'S TREE",64,"svart"],["ON PURPOSE",74,"svart"],"~","~"],stamplar=[dict(t=.38,text="x 3",y=790,stl=170)]),
S(26.92,klipp='chock.mp4',**{'in':1.1},fart=.98),
S(28.82,klipp='plantor.mp4',**{'in':1.0},fart=1.0,whoosh=1)]
H,M=('gul',-110),('turkos',110)
ph=[("You cut down/my TREE!",H),("It was blocking/my lake view.",M),("My grandfather/planted it!",H),("I told you/no.",H),("/TWICE!",H),("The branches hung/over MY deck.",M),("Then cut/the BRANCHES!",H),("/Relax.",M),("/It's a tree.",M),("Send me/the bill.",M),("In/Washington state,",0),("he could trim/every branch",0),("at his/line.",0),("But the trunk/was HERS.",0),("So a jury/prices",0),("the/damage:",0),("/$17,000",0),("And since/he KNEW",0),("it was/hers,",0),("the law/TRIPLES it.",0),("/$51,000",0),("for a/VIEW.",0),("And right/in that view,",0),("she just/planted",0),("TWO/more.",0)]
i=0;text=[]
for p,v in ph:
    a,b=p.split('/');n=len(a.split())+len(b.split());w=[x[1] for x in o[i:i+n]];assert w==(a+' '+b).split(),(w,p)
    text.append([o[i][0],0,a.upper(),b.upper()]+(list(v) if v else []));i+=n
assert i==len(o)
for k,c in enumerate(text):
    c[1]=text[k+1][0] if k+1<len(text) else D
    if c[3]=='THE BRANCHES!':c[1]=10.6
    if c[3]=='$17,000':c[1]=c[0]        # står redan på räkningen
    if c[3] in('$51,000','VIEW.'):c[1]=c[0]
P=dict(font='Anton.ttf',rost='vox2.wav',langd=D,whoosh=0,shots=shots,text=text,
topp=[dict(t=16.1,till=18.16,text="HIS SIDE",stl=170,farg='turkos',y=300),dict(t=18.75,till=19.86,text="HER SIDE",stl=150,farg='gul',y=1140),
dict(t=21.74,till=23.16,text="$17,000",stl=200,farg='rod',y=1010,rot=-3),dict(t=26.95,till=28.82,text="$51,000",stl=260,farg='rod',y=1400,rot=-3),dict(t=28.05,till=28.82,text="FOR A VIEW",stl=130,farg='vit',y=1590,rot=-3)],
fx=[[0,'small',.3],[6.56,'small',.16],[21.74,'small',.35],[25.98,'small',.45],[26.95,'small',.4],[31.05,'ding',.05]],
miljo=[[0,14.7,'vind',.012],[14.7,25.1,'vind',.007],[24.3,25.16,'puls',.12],[28.82,31.85,'vind',.012]],
tyst=[[25.16,25.6]])
json.dump(P,open('plan_trad.json','w'),indent=1)
