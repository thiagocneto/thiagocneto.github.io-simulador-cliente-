# Gera data.json do Simulador Cliente no nível cliente × SKU (Codigo Consolidado) × Exceção
import pandas as pd, numpy as np, json, sys
OUT='2027 | Nov Actual Pós Signoff Nov'
df=pd.read_pickle('sim/base.pkl'); df=df[df['Outlook'].notna()].copy()
N=['SellIn (VL)','SellOut (VL)','SellOut Médio (VL)','estoque (VL)','SellIn (UN)','SellOut (UN)','SellOut Médio (UN)','estoque (UN)']
for c in N+['Mes']: df[c]=pd.to_numeric(df[c],errors='coerce').fillna(0)
bad={'0x2a','0.0','nan','None'}
for c in ['Marca','Canal','Tipo de Cliente','Categoria','Tipo','Exceção','Nome Cliente','BU','Familia','Descrição']:
    df[c]=df[c].astype(str).str.strip().map(lambda v:'(sem cadastro)' if v in bad else v)
df['cod']=df['Codigo Consolidado'].astype(str).str.strip().str.replace(r'\.0+$','',regex=True).str.zfill(6)
df['St']=df['Status Marca'].astype(str).map({'1.0':'Ativa','0.0':'Inativa'}).fillna('(sem cadastro)')
ok=df[df['Marca']!='(sem cadastro)']
md=lambda s:s.mode()[0]
for c in ['BU Old','Segmento','Curva']: df[c]=df[c].astype(str).str.strip().map(lambda v:'' if v in bad else v)
ok=df[df['Marca']!='(sem cadastro)']
row=lambda g:[md(g['Descrição']),md(g['Marca']),md(g['Tipo']),md(g['St']),md(g['BU Old']),md(g['BU']),md(g['Familia']),md(g['Segmento']),md(g['Curva'])]
SKU={c:row(g) for c,g in df.groupby('cod')}
for c,g in ok.groupby('cod'): SKU[c]=row(g)
FAM={f:md(g) for f,g in ok.groupby(ok['Familia'].str.upper())['Marca']}
ST={m:md(g) for m,g in ok.groupby('Marca')['St']}
MK={m:[md(g['Categoria']),md(g['BU'])] for m,g in ok.groupby('Marca')}
CLI={c:[md(g['Canal']),md(g['Tipo de Cliente'])] for c,g in df.groupby('Nome Cliente')}
d=df[df['Outlook']==OUT]
a=d.groupby(['Nome Cliente','cod','Exceção','Mes'])[N].sum().reset_index()
C=sorted(a['Nome Cliente'].unique());P=sorted(a['cod'].unique());X=sorted(a['Exceção'].unique())
ci={v:i for i,v in enumerate(C)};pi={v:i for i,v in enumerate(P)};xi={v:i for i,v in enumerate(X)}
series=[]
for (c,p,x),g in a.groupby(['Nome Cliente','cod','Exceção']):
    arr=np.zeros((8,12))
    for r in g.itertuples(index=False): arr[:,int(r.Mes)-1]=[getattr(r,f'_{i+4}') for i in range(8)]
    arr=np.round(arr).astype(int)
    if not arr.any(): continue
    series.append([0,ci[c],pi[p],xi[x]]+[list(map(int,row)) for row in arr])
out={'fonte':'Hi-Lo_Dezembro_26_V2.xlsb (aba Base)','dims':{'o':[OUT],'c':C,'p':P,'x':X},'ano':[2027],
 'sku':{p:SKU[p] for p in P},'mk':MK,'cli':CLI,'cad':{'sku':SKU,'fam':FAM,'st':ST},
 'campos':['siV','soV','smV','esV','siU','soU','smU','esU'],'s':series}
json.dump(out,open('sim/data.json','w'),separators=(',',':'),ensure_ascii=False)
print(len(series),file=sys.stderr)
