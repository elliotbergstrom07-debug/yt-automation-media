import json
raw="The@0.00 proof@0.18 in@0.42 his@0.58 pocket@0.72 could@1.00 DESTROY@1.22 him.@1.72 Sixty@2.44 hours@2.66 of@2.92 overtime.@3.12 Not@3.86 one@4.00 paid.@4.36 So@4.98 he@5.16 hits@5.28 record,@5.44 pockets@6.12 the@6.30 phone,@6.50 and@6.96 knocks.@7.10 His@7.70 boss@7.80 shuts@8.08 the@8.36 office@8.58 door.@8.84 Yeah,@9.40 I@9.86 cut@9.96 your@10.12 hours.@10.30 PROVE@10.92 it.@11.22 He@11.52 just@11.66 DID!@11.88 Except,@12.54 behind@13.18 closed@13.44 doors@13.78 in@14.02 California,@14.18 the@15.04 secret@15.14 recording@15.46 IS@15.94 the@16.32 crime.@16.54 His@17.00 wage@17.10 case?@17.34 Can't@17.96 use@18.12 the@18.24 tape.@18.40 She@18.90 can@19.04 sue@19.24 HIM@19.46 for@19.82 five@20.08 thousand@20.30 dollars.@20.66 And@21.36 he@21.52 could@21.78 get@21.98 a@22.12 year@22.24 in@22.42 jail.@22.62 Or@23.12 state@23.26 prison.@23.56 His@24.10 kitchen@24.24 calendar?@24.50 That@25.08 was@25.18 LEGAL@25.34 proof.@25.60 But@26.30".split()
o=[(round(float(z.split('@')[1])+(.45 if float(z.split('@')[1])>14.98 else 0),2),z.split('@')[0]) for z in raw];D=27.2
S=lambda t,**k:dict(t=t,**k)
shots=[S(0,klipp='ref.mp4',**{'in':.3},fart=1.2,zoom=1.12,mitt=[.45,.6],blixt=0),
S(1.2,klipp='ref.mp4',**{'in':2.75},fart=.9),
S(2.42,bild='kal_ren.png',zoom=[1.25,1.5],fran=[.5,.44],till=[.5,.4],whoosh=1),
S(3.82,bild='ref.png',zoom=[1.5,1.7],mitt=[.55,.25]),
S(4.96,klipp='ref.mp4',**{'in':0},fart=1.0,zoom=1.5,mitt=[.45,.66]),
S(6.94,bild='ficka.png',zoom=[1.0,1.12],fran=[.5,.5],till=[.4,.45]),
S(7.68,bild='boss.png',zoom=[1.9,1.35],fran=[.8,.72],till=[.62,.42],whoosh=1),
S(9.36,klipp='boss.mp4',**{'in':1.55},fart=1.05,zoom=1.15,mitt=[.6,.45]),
S(11.5,klipp='seger.mp4',**{'in':.2},fart=1.1),
S(12.52,bild='ficka.png',zoom=[1.5,1.9],fran=[.5,.2],till=[.5,.18],whoosh=1),
S(14.0,klipp='seger.mp4',**{'in':1.05},fart=.36,zoom=1.2,mitt=[.5,.38]),
S(15.45,klipp='seger.mp4',**{'in':1.75},fart=1.15),
S(16.36,bild='bord.png',zoom=[1.6,1.7],mitt=[.35,.6],rader=[["CALIFORNIA",66,"svart"],["PENAL CODE 632",92,"svart"],"-",["RECORDING A",74,"svart"],["PRIVATE TALK",92,"svart"],["WITHOUT CONSENT",74,"svart"],"~","~"],stamplar=[dict(t=.5,text="CRIME",y=790,stl=140)]),
S(17.42,bild='sal.png',zoom=[1.0,1.15],mitt=[.5,.5]),
S(18.38,bild='bord.png',zoom=[2.3,2.6],mitt=[.34,.59]),
S(19.32,klipp='bord.mp4',**{'in':.0},fart=1.1),
S(21.78,bild='bank.png',zoom=[1.0,1.25],fran=[.5,.5],till=[.5,.45],whoosh=1),
S(23.54,bild='bank.png',zoom=[2.3,2.6],mitt=[.5,.4]),
S(24.52,bild='kal_ren.png',zoom=[1.0,1.18],mitt=[.5,.5],whoosh=1),
S(26.72,klipp='ref.mp4',**{'in':.05},fart=1.0,zoom=1.12,mitt=[.45,.6])]
ph="The proof/in his pocket|could/DESTROY him.|Sixty hours/of overtime.|Not one/paid.|So he/hits record,|pockets/the phone,|and/knocks.|His boss shuts/the office door.|Yeah, I cut/your hours.|/PROVE it.|He just/DID!|/Except,|behind/closed doors|in/California,|the secret/recording|IS the/crime.|His/wage case?|Can't use/the tape.|She can/sue HIM|for five/thousand dollars.|And he/could get|a year/in jail.|Or/state prison.|His kitchen/calendar?|That was/LEGAL proof.|/But".split('|')
i=0;text=[]
for p in ph:
    a,b=p.split('/');n=len(a.split())+len(b.split());w=[x[1] for x in o[i:i+n]];assert w==(a+' '+b).split(),(w,p)
    text.append([o[i][0],0,a.upper(),b.upper()]);i+=n
assert i==len(o)
boss=('YOUR HOURS.','PROVE IT.')
for k,c in enumerate(text):
    c[1]=text[k+1][0] if k+1<len(text) else D
    if c[3]=='CALIFORNIA,':c[1]=14.98
    if c[3]=='CRIME.':c[1]=16.84
    if c[3] in boss:c+=['turkos',0]
    if c[3] in('THOUSAND DOLLARS.','IN JAIL.','OF OVERTIME.','THE TAPE.'):c[1]=c[0]
P=dict(font='Anton.ttf',rost='vox2.wav',langd=D,whoosh=0,shots=shots,text=text,
topp=[dict(t=2.44,till=3.82,text="60 HOURS",stl=230,farg='gul',y=1330,rot=-3,under="OVERTIME",ustl=130),
dict(t=18.41,till=19.32,text="NO TAPE",stl=230,farg='rod',y=1390,rot=-3),
dict(t=20.3,till=21.78,text="$5,000",stl=260,farg='rod',y=1400,rot=-3),
dict(t=22.6,till=23.54,text="1 YEAR",stl=230,farg='rod',y=1330,rot=-3,under="IN JAIL",ustl=150)],
fx=[[0,'small',.25],[7.12,'small',.3],[7.34,'small',.3],[8.9,'small',.35],[16.86,'small',.45],[18.42,'small',.3],[20.35,'small',.4],[22.62,'galler',.3],[25.8,'ding',.06]],
miljo=[[0,7.68,'rum',.012],[7.68,11.5,'lysror',.010],[11.5,14.98,'rum',.010],[14.1,14.98,'puls',.12],[17.42,24.5,'rum',.014],[24.5,27.2,'vind',.008]],
tyst=[[14.98,15.43]])
json.dump(P,open('plan.json','w'),indent=1)
