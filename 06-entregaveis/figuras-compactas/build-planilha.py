import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import LineChart, Reference
from openpyxl.utils import get_column_letter as L

s=pd.read_pickle('/tmp/claude-0/s/575521320198/scratchpad/seats.pkl')
s['h']=s.avg_weekly_actions>10
s['r']=s.act|(s.weeks_active>8)
SEG=['Mid-Market','SMB','Enterprise']
INFLOW={'Mid-Market':64,'SMB':28,'Enterprise':100}

F='Arial'
f_norm=Font(name=F,size=10); f_b=Font(name=F,size=10,bold=True)
f_in=Font(name=F,size=10,color='0000FF'); f_link=Font(name=F,size=10,color='008000')
f_h=Font(name=F,size=10,bold=True,color='FFFFFF'); f_t=Font(name=F,size=14,bold=True)
f_note=Font(name=F,size=9,italic=True,color='595959')
fill_h=PatternFill('solid',fgColor='1F3864'); fill_y=PatternFill('solid',fgColor='FFFF00')
fill_s=PatternFill('solid',fgColor='D9E2F3'); fill_k=PatternFill('solid',fgColor='FCE4EC')
thin=Side(style='thin',color='BFBFBF'); box=Border(left=thin,right=thin,top=thin,bottom=thin)
PCT='0.0%'; N1='#,##0.0'; N0='#,##0'; BRL='"R$" #,##0;("R$" #,##0);-'

wb=Workbook(); ws=wb.active; ws.title='Modelo'; wa=wb.create_sheet('Análise')
AN="'Análise'!"

def put(w,ref,v,font=f_norm,fmt=None,fill=None,al=None,border=True):
    c=w[ref]; c.value=v; c.font=font
    if fmt: c.number_format=fmt
    if fill: c.fill=fill
    if al: c.alignment=al
    if border: c.border=box
    return c
def head(w,row,labels,col=1):
    for i,t in enumerate(labels):
        put(w,f'{L(col+i)}{row}',t,f_h,fill=fill_h,al=Alignment(wrap_text=True,vertical='center',horizontal='center' if i else 'left'))
def sect(w,row,t,ncol=11):
    for i in range(1,ncol+1): w.cell(row=row,column=i).fill=fill_s
    w.cell(row=row,column=1,value=t).font=Font(name=F,size=11,bold=True)

# ============ ANÁLISE ============
wa.column_dimensions['A'].width=46
for i in range(2,16): wa.column_dimensions[L(i)].width=14
wa['A1'].value='Análise estruturada dos dados: Shift Copilot'; wa['A1'].font=f_t
notes=['Fonte: shift-copilot-case-data.xlsx (extração de 2026-05-31; 999 usuários). Valores em azul vêm dos dados; valores em preto são fórmulas desta aba.',
'Ativo = usou o produto nos últimos ~21 dias. Retenção na semana 8 = usuário ainda ativo ou com mais de 8 semanas de uso, medida só em quem tem 8 semanas ou mais de vida.',
'Hábito = média de mais de 10 ações por semana. Os dados não trazem o uso semana a semana de cada usuário: o hábito é medido pela média de toda a vida, e não "até a semana 3".',
'Novos a cada 90 dias: entrada média da janela observada (análise de entrada e tendência), arredondada. Em SMB a entrada vem caindo (de 35 por mês em mar/2025 para 4 em mai/2026; ver seção 8), então 28 é generoso.']
for i,t in enumerate(notes): wa.cell(row=2+i,column=1,value=t).font=f_note
ref={}

# S1 segmentos
r=7; sect(wa,r,'1. Onde a perda é maior (os três segmentos)',12)
head(wa,r+1,['Segmento','Usuários que entraram','Já saíram','% que já saiu','Entrada média por mês','Novos a cada 90 dias (entrada)','Base da semana 8 (usuários)','Retidos na semana 8','Retenção na semana 8','Preço por usuário por mês (R$)','Perda esperada a cada 90 dias (usuários)','Receita em risco por ano (R$)'])
wa.row_dimensions[r+1].height=54
for i,k in enumerate(SEG):
    x=s[s.seg==k];o=x[x.age_w>=8];rr=r+2+i; ref['seg_'+k]=rr
    put(wa,f'A{rr}',k,f_b)
    put(wa,f'B{rr}',len(x),f_in,N0); put(wa,f'C{rr}',int((~x.act).sum()),f_in,N0)
    put(wa,f'D{rr}',f'=C{rr}/B{rr}',fmt=PCT); put(wa,f'E{rr}',f'=F{rr}/3',fmt=N1)
    put(wa,f'F{rr}',INFLOW[k],f_in,N0); put(wa,f'G{rr}',len(o),f_in,N0); put(wa,f'H{rr}',int(o.r.sum()),f_in,N0)
    put(wa,f'I{rr}',f'=H{rr}/G{rr}',fmt=PCT); put(wa,f'J{rr}',int(x.seat_price.iloc[0]),f_in,BRL)
    put(wa,f'K{rr}',f'=F{rr}*(1-I{rr})',fmt=N1); put(wa,f'L{rr}',f'=K{rr}*J{rr}*12',fmt=BRL)
rt=r+5; put(wa,f'A{rt}','Total',f_b)
for c_ in 'BC': put(wa,f'{c_}{rt}',f'=SUM({c_}{r+2}:{c_}{r+4})',f_b,N0)
put(wa,f'D{rt}',f'=C{rt}/B{rt}',f_b,PCT); put(wa,f'F{rt}',f'=SUM(F{r+2}:F{r+4})',f_b,N0)
put(wa,f'G{rt}',f'=SUM(G{r+2}:G{r+4})',f_b,N0); put(wa,f'H{rt}',f'=SUM(H{r+2}:H{r+4})',f_b,N0)
put(wa,f'I{rt}',f'=SUMPRODUCT(I{r+2}:I{r+4},F{r+2}:F{r+4})/F{rt}',f_b,PCT)
put(wa,f'L{rt}',f'=SUM(L{r+2}:L{r+4})',f_b,BRL)
ref['seg_total']=rt
wa.cell(row=rt+1,column=1,value='Retenção total = média das retenções por segmento ponderada pela entrada a cada 90 dias (57,4%). Receita em risco = perda esperada × preço × 12.').font=f_note

# S2 habito x retenção
r=rt+3; sect(wa,r,'2. O hábito separa quem fica de quem sai (retenção na semana 8, usuários com 8 semanas ou mais)',15)
head(wa,r+1,['Segmento','Com hábito (usuários)','Com hábito, retidos','Retenção com hábito','Sem hábito (usuários)','Sem hábito, retidos','Retenção sem hábito','Parcela com hábito','Diferença (pontos de retenção)'])
wa.row_dimensions[r+1].height=40
for i,k in enumerate(['Mid-Market','SMB']):
    x=s[(s.seg==k)&(s.age_w>=8)];rr=r+2+i;ref['hab_'+k]=rr
    a=x[x.h];b=x[~x.h]
    put(wa,f'A{rr}',k,f_b); put(wa,f'B{rr}',len(a),f_in,N0); put(wa,f'C{rr}',int(a.r.sum()),f_in,N0); put(wa,f'D{rr}',f'=C{rr}/B{rr}',fmt=PCT)
    put(wa,f'E{rr}',len(b),f_in,N0); put(wa,f'F{rr}',int(b.r.sum()),f_in,N0); put(wa,f'G{rr}',f'=F{rr}/E{rr}',fmt=PCT)
    put(wa,f'H{rr}',f'=B{rr}/(B{rr}+E{rr})',fmt=PCT); put(wa,f'I{rr}',f'=D{rr}-G{rr}',fmt=PCT)
m=s[s.seg=='Mid-Market']; o_=m[m.age_w>=8]; lost=m[~m.act]
wa.cell(row=r+4,column=1,value=f'Em Mid-Marke​t, {int((~m.act&~m.h).sum())} dos {len(lost)} usuários que já saíram nunca chegaram ao hábito. O padrão se repete em SMB: o hábito é o que separa quem fica de quem sai.'.replace('​','')).font=f_note

# S3 timing perdas MM
r=r+6; sect(wa,r,'3. Quando saem (Mid-Market, usuários que já saíram, por semanas de uso)',15)
head(wa,r+1,['Faixa','Usuários','% das saídas','% acumulado'])
bins=pd.cut(lost.weeks_active,[-1,1,3,8,1000],labels=['Semana 1','Semanas 2 a 3','Semanas 4 a 8','Semana 9 em diante']).value_counts().sort_index()
r0=r+2
for i,(k,v) in enumerate(bins.items()):
    rr=r0+i; put(wa,f'A{rr}',k,f_b); put(wa,f'B{rr}',int(v),f_in,N0)
    put(wa,f'C{rr}',f'=B{rr}/SUM($B${r0}:$B${r0+3})',fmt=PCT); put(wa,f'D{rr}',f'=SUM($C${r0}:C{rr})',fmt=PCT)
ref['timing']=r0

# S4 FV -> habito
r=r0+5; sect(wa,r,'4. O primeiro resultado útil abre a porta para o hábito (Mid-Market, todos os usuários)',15)
head(wa,r+1,['Primeiro resultado útil até o dia 7','Usuários','Chegaram ao hábito','% que chega ao hábito'])
for i,(lab,v) in enumerate([('Sim',True),('Não',False)]):
    x=m[m.first_value_by_day7==v];rr=r+2+i
    put(wa,f'A{rr}',lab,f_b); put(wa,f'B{rr}',len(x),f_in,N0); put(wa,f'C{rr}',int(x.h.sum()),f_in,N0); put(wa,f'D{rr}',f'=C{rr}/B{rr}',fmt=PCT)
ref['fv_yes']=r+2
put(wa,f'A{r+4}','Primeiro resultado útil em Mid-Market (contrapeso)',f_b); put(wa,f'B{r+4}',f'=B{r+2}/(B{r+2}+B{r+3})',fmt=PCT); ref['fv_share']=r+4
nh_=o_[(o_.first_value_by_day7)&(~o_.h)]
wa.cell(row=r+5,column=1,value=f'Entre os usuários com 8 semanas ou mais, {len(nh_)} tiveram o primeiro resultado e não criaram hábito, e {round(100*(1-nh_.r.mean()))} em cada 100 deles saíram (seção 5): é o grupo em que a aposta atua.').font=f_note

# S5 fatores
r=r+7; sect(wa,r,'5. Fatores que movem e que não movem a retenção (Mid-Market, usuários com 8 semanas ou mais)',12)
head(wa,r+1,['Fator','Com: usuários','Com: retidos','Com: retenção','Sem: usuários','Sem: retidos','Sem: retenção','Diferença (pontos)'])
o=m[m.age_w>=8]
facs=[('Gerente de sucesso (CSM)','has_csm'),('Patrocinador executivo','exec_sponsor'),('Reportou resposta errada','reported_quality_issue'),('Primeiro resultado útil até o dia 7','first_value_by_day7')]
for i,(lab,col) in enumerate(facs):
    rr=r+2+i;a=o[o[col]];b=o[~o[col]]
    put(wa,f'A{rr}',lab,f_b); put(wa,f'B{rr}',len(a),f_in,N0); put(wa,f'C{rr}',int(a.r.sum()),f_in,N0); put(wa,f'D{rr}',f'=C{rr}/B{rr}',fmt=PCT)
    put(wa,f'E{rr}',len(b),f_in,N0); put(wa,f'F{rr}',int(b.r.sum()),f_in,N0); put(wa,f'G{rr}',f'=F{rr}/E{rr}',fmt=PCT); put(wa,f'H{rr}',f'=D{rr}-G{rr}',fmt=PCT)
nhx=o[~o.h]; a=nhx[nhx.first_value_by_day7]; b=nhx[~nhx.first_value_by_day7]; rr=r+6
put(wa,f'A{rr}','Primeiro resultado útil, só entre quem não criou hábito',f_b); put(wa,f'B{rr}',len(a),f_in,N0); put(wa,f'C{rr}',int(a.r.sum()),f_in,N0); put(wa,f'D{rr}',f'=C{rr}/B{rr}',fmt=PCT)
put(wa,f'E{rr}',len(b),f_in,N0); put(wa,f'F{rr}',int(b.r.sum()),f_in,N0); put(wa,f'G{rr}',f'=F{rr}/E{rr}',fmt=PCT); put(wa,f'H{rr}',f'=D{rr}-G{rr}',fmt=PCT)
ref['fac']=r+2
wa.cell(row=r+8,column=1,value='Gerente de sucesso e patrocinador: a diferença do patrocinador vem de 36 usuários em 4 contas (amostra pequena). Resposta errada: quem reportou fica menos, mas o efeito é menor que o do hábito.').font=f_note
r=r+9
rr=r
put(wa,f'A{rr}','Média de funções por usuário: todos (contrapeso)',f_b); put(wa,f'B{rr}',float(m.features_used_count.mean()),f_in,N1); ref['funcs']=rr
put(wa,f'A{rr+1}','Média de funções por usuário: com hábito',f_b); put(wa,f'B{rr+1}',float(m[m.h].features_used_count.mean()),f_in,N1)
put(wa,f'A{rr+2}','Média de funções por usuário: sem hábito',f_b); put(wa,f'B{rr+2}',float(m[~m.h].features_used_count.mean()),f_in,N1)

# S6 curva
r=rr+4; sect(wa,r,'6. Curva de retenção por semana (Mid-Market): quem ainda usa o produto na semana t, entre quem tem pelo menos t semanas de vida',15)
head(wa,r+1,['Semana desde a entrada','Retenção (todos)'])
c0=r+2; ref['curve']=c0
for t in range(0,21):
    rr=c0+t; put(wa,f'A{rr}',t,f_b,N0)
    if t==0: put(wa,f'B{rr}',1.0,f_in,PCT)
    else:
        x=m[m.age_w>=t]; put(wa,f'B{rr}',float((x.act|(x.weeks_active>t)).mean()),f_in,PCT)
wa.cell(row=c0+21,column=1,value='Depois da semana 8 a curva quase não cai (38% na semana 8, 32% na semana 20). ').font=f_note

# S7 contrapesos
r=c0+23; sect(wa,r,'7. Contrapesos: valor de hoje e limite para recuar',15)
head(wa,r+1,['Contrapeso','Hoje','Recuar se','Fonte'])
cps=[('Primeiro resultado útil até o dia 7 (Mid-Market)',f'=B{ref["fv_share"]}',0.45,PCT,'Seção 4 desta aba'),
('Funções usadas por usuário novo (Mid-Market)',f'=B{ref["funcs"]}',4,N1,'Seção 5 desta aba'),
('Retenção do SMB na semana 8 (leitura em seis meses)',f'=I{ref["seg_SMB"]}',0.22,PCT,'Seção 1 desta aba'),
('Retenção na semana 8 de quem tem hábito (Mid-Market)',f'=D{ref["hab_Mid-Market"]}',0.85,PCT,'Seção 2 desta aba')]
for i,(lab,v,lim,fm,src) in enumerate(cps):
    rr=r+2+i; put(wa,f'A{rr}',lab,f_b); put(wa,f'B{rr}',v,fmt=fm); put(wa,f'C{rr}',lim,f_in,fm); put(wa,f'D{rr}',src)
    put(wa,f'E{rr}',f'=IF(B{rr}<C{rr},"RECUAR","dentro do limite")')
ref['cp']=r+2

# S8 contas, saídas e entrada por mês (apoia Figura 3 e seção 3 do documento)
import pandas as pd2
_f='/home/user/enter-case/03-dados/shift-copilot-case-data.xlsx'
_a=pd2.read_excel(_f,sheet_name='accounts',header=3)
_mp={'enterprise':'Enterprise','ent':'Enterprise','mm':'Mid-Market','mid market':'Mid-Market','mid-market':'Mid-Market','smb':'SMB'}
_a['seg']=_a.segment.astype(str).str.strip().str.lower().map(_mp)
r8=r+8; sect(wa,r8,'8. Contas, saídas e entrada por mês (apoia a comparação entre segmentos e a seção 3 do documento)',12)
head(wa,r8+1,['Segmento','Contas','Contas em risco','Receita mensal em risco (R$)','Receita mensal total (R$)','% da receita da conta em risco','% da receita da empresa','Saídas (usuários)','Saídas em até 3 semanas de uso','% das saídas em até 3 semanas'])
for i,sg in enumerate(SEG):
    rr=r8+2+i; x=_a[_a.seg==sg]; ar=x[x.account_status=='at_risk']; lo=s[(s.seg==sg)&(~s.act)]
    put(wa,f'A{rr}',sg,f_b); put(wa,f'B{rr}',len(x),f_in,N0); put(wa,f'C{rr}',len(ar),f_in,N0)
    put(wa,f'D{rr}',int(ar.mrr_current.sum()),f_in,BRL); put(wa,f'E{rr}',int(x.mrr_current.sum()),f_in,BRL)
    put(wa,f'F{rr}',f'=D{rr}/E{rr}',fmt=PCT); put(wa,f'G{rr}',f'=E{rr}/SUM($E${r8+2}:$E${r8+4})',fmt=PCT)
    put(wa,f'H{rr}',len(lo),f_in,N0); put(wa,f'I{rr}',int((lo.weeks_active<=3).sum()),f_in,N0); put(wa,f'J{rr}',f'=I{rr}/H{rr}',fmt=PCT)
ref['acc']=r8+2
wa.cell(row=r8+5,column=1,value='Fonte das contas: aba accounts do arquivo de dados (receita mensal atual, status "at_risk"). Usuários novos por mês da Figura 3 = coluna F da seção 1 dividida por 3.').font=f_note
rm=r8+7
head(wa,rm,['Mês de entrada','Mid-Market','SMB','Enterprise'])
_s=s.assign(ym=s.onb.dt.to_period('M')); tab=_s.groupby(['ym','seg']).size().unstack().fillna(0).astype(int)
for i,(ym,row) in enumerate(tab.iterrows()):
    rr=rm+1+i; put(wa,f'A{rr}',str(ym),f_b)
    for j,sg in enumerate(SEG): put(wa,f'{L(2+j)}{rr}',int(row[sg]),f_in,N0)
rl=rm+len(tab)
wa.cell(row=rl+1,column=1,value='Usuários novos por mês e segmento (data de onboarding). O SMB caiu de 35 em mar/2025 para 4 em mai/2026; o Enterprise fechou mai/2026 com 65.').font=f_note
rq=rl+3
head(wa,rq,['Outros números citados no documento','Valor','Fonte'])
oth=[('Usuários de Mid-Market que reportaram resposta errada (todos)',float(m.reported_quality_issue.mean()),PCT,'Arquivo de dados, aba seats'),
('Enterprise: parcela de usuários com hábito (8 semanas ou mais)',float(s[(s.seg=='Enterprise')&(s.age_w>=8)].h.mean()),PCT,'Arquivo de dados, aba seats (128 de 263)'),
('Contas pedindo citações de fonte',11,N0,'Aba feature_requests'),
('Custo de conquistar um cliente em Mid-Market (R$)',6000,BRL,'Aba unit_economics (CAC por logo)')]
for i,(lab,v,fm,src) in enumerate(oth):
    rr=rq+1+i; put(wa,f'A{rr}',lab,f_b); put(wa,f'B{rr}',v,f_in,fm); put(wa,f'C{rr}',src)


# ============ MODELO ============
ws.column_dimensions['A'].width=70
for i in range(2,12): ws.column_dimensions[L(i)].width=14
ws['A1'].value='Modelo de impacto: Shift Copilot, retenção de usuários novos de Mid-Market'; ws['A1'].font=f_t
ws['A2'].value='Mude uma das três células amarelas (premissas) e a retenção, os usuários salvos e a receita se movem juntos. Azul = dado ou entrada; verde = vem da aba Análise; preto = fórmula.'; ws['A2'].font=f_note
MM=ref['seg_Mid-Market']; HM=ref['hab_Mid-Market']; TT=ref['seg_total']

sect(ws,4,'1. Três premissas editáveis (amarelo) e um parâmetro fixo')
prem=[('Aumento do hábito até a semana 3 (pontos percentuais)',0.15,PCT,'Hoje 28 em cada 100 criam hábito; a meta é +15 pontos (43 em cada 100).'),
('Parte do efeito causada pela aposta',0.70,PCT,'Estimativa: não há dado que meça a causa. O caso conservador usa 50%.'),
('Persistência da receita depois da semana 8',0.84,'0.00','16% dos usuários retidos na semana 8 ainda saem depois. Estimativa.'),
('Parâmetro fixo, não é premissa: semanas até o efeito pleno (rampa de lançamento)',4,'0','Suposição de modelagem: o efeito sobe de forma linear até esta semana. Só muda a leitura do dia 90.')]
for i,(lab,v,fm,nt) in enumerate(prem):
    rr=5+i; put(ws,f'A{rr}',lab,f_b if i<3 else f_note); put(ws,f'B{rr}',v,f_in,fm,fill_y if i<3 else None); ws[f'C{rr}'].value=nt; ws[f'C{rr}'].font=f_note

sect(ws,10,'2. Linha de base de hoje')
base=[('Usuários novos de Mid-Market a cada 90 dias',f"={AN}F{MM}",N0,''),
('Hábito até a semana 3 hoje',f"={AN}H{HM}",PCT,'87 de 310 usuários com 8 semanas ou mais.'),
('Retenção na semana 8 de quem tem hábito',f"={AN}D{HM}",PCT,''),
('Retenção na semana 8 de quem não tem hábito',f"={AN}G{HM}",PCT,''),
('Retenção na semana 8 hoje (métrica de resultado)',f"={AN}I{MM}",PCT,'De cada 100 usuários novos, quantos ainda usam o Copilot na semana 8.'),
('Preço por usuário por mês (R$)',f"={AN}J{MM}",BRL,'Preço de lista.'),
('Usuários novos da empresa a cada 90 dias (três segmentos)',f"={AN}F{TT}",N0,''),
('Retenção na semana 8 da empresa hoje',f"={AN}I{TT}",PCT,'Média ponderada pela entrada.')]
for i,(lab,fo,fm,nt) in enumerate(base):
    rr=11+i; put(ws,f'A{rr}',lab); put(ws,f'B{rr}',fo,f_link,fm); ws[f'C{rr}'].value=nt; ws[f'C{rr}'].font=f_note
# rows: 11 novos,12 hab,13 rh,14 rn,15 ret8,16 preco,17 novos_emp,18 ret_emp
put(ws,'A19','Conferência: retenção calculada (hábito × retenção) menos medida'); put(ws,'B19','=B12*B13+(1-B12)*B14-B15',fmt='0.0000%'); ws['C19'].value='Deve ser zero.'; ws['C19'].font=f_note

sect(ws,21,'3. A conta de impacto (a mesma cadeia do documento)')
chain=[('Efeito de cada ponto de hábito sobre a retenção','=B13-B14','0.00','Retenção com hábito menos sem hábito.'),
('Hábito até a semana 3 com a aposta','=B12+B5',PCT,''),
('Ganho de retenção na semana 8 (pontos)','=B5*B22*B6',PCT,'Aumento do hábito × efeito × parte causada pela aposta.'),
('Retenção na semana 8 com a aposta (meta)','=B15+B24',PCT,'Métrica de resultado.'),
('Usuários salvos a cada 90 dias','=B11*B24',N1,''),
('Perda esperada hoje a cada 90 dias (usuários)','=B11*(1-B15)',N1,''),
('Parte da perda evitada','=B26/B27',PCT,''),
('Valor de cada usuário salvo por ano (R$)','=B16*12*B7',BRL,'Preço × 12 meses × persistência.'),
('Receita recuperada por ano, a cada 90 dias de entrada (R$)','=B26*B29',BRL,''),
('Retenção da empresa com a aposta','=(B18*B17+B26)/B17',PCT,''),
('Ganho na empresa (pontos)','=B31-B18',PCT,'')]
for i,(lab,fo,fm,nt) in enumerate(chain):
    rr=22+i; bold = rr in (24,25,30)
    put(ws,f'A{rr}',lab,f_b if bold else f_norm); put(ws,f'B{rr}',fo,f_b if bold else f_norm,fm,fill_k if bold else None)
    ws[f'C{rr}'].value=nt; ws[f'C{rr}'].font=f_note

# cenários
sect(ws,34,'4. Cenários')
head(ws,35,['','Conservador','Meta (premissas atuais)','Otimista'])
ws.row_dimensions[35].height=30
put(ws,'A36','Aumento do hábito (pontos percentuais)'); put(ws,'B36',0.10,f_in,PCT); put(ws,'C36','=B5',fmt=PCT); put(ws,'D36',0.15,f_in,PCT)
put(ws,'A37','Parte causada pela aposta'); put(ws,'B37',0.50,f_in,PCT); put(ws,'C37','=B6',fmt=PCT); put(ws,'D37',1.0,f_in,PCT)
rows=[('Ganho de retenção na semana 8 (pontos)','={c}36*$B$22*{c}37',PCT),('Retenção na semana 8',  '=$B$15+{c}38',PCT),
('Usuários salvos a cada 90 dias','=$B$11*{c}38',N1),('Receita recuperada por ano (R$)','={c}40*$B$29',BRL),('Parte da perda evitada','={c}40/$B$27',PCT)]
for i,(lab,fo,fm) in enumerate(rows):
    rr=38+i; put(ws,f'A{rr}',lab)
    for c_ in 'BCD': put(ws,f'{c_}{rr}',fo.format(c=c_),fmt=fm)

# trajetória
sect(ws,44,'5. Trajetória de 90 dias: uma coorte de usuários novos por semana, 13 semanas')
head(ws,45,['Semana de entrada','Usuários novos','Efeito do lançamento (rampa)','Hábito até a semana 3: hoje','Hábito até a semana 3: com a aposta','Retenção na semana 8: hoje','Retenção na semana 8: com a aposta','Usuários salvos na coorte','Usuários salvos acumulados','Receita recuperada por ano, acumulada (R$)','Semana 8 já medida no dia 90?'])
ws.row_dimensions[45].height=66
for t in range(1,14):
    rr=45+t
    put(ws,f'A{rr}',t,f_b,'0')
    put(ws,f'B{rr}','=$B$11/13',fmt=N1); put(ws,f'C{rr}',f'=MIN(1,A{rr}/$B$8)',fmt='0%')
    put(ws,f'D{rr}','=$B$12',fmt=PCT); put(ws,f'E{rr}',f'=$B$12+$B$5*C{rr}',fmt=PCT)
    put(ws,f'F{rr}','=$B$15',fmt=PCT); put(ws,f'G{rr}',f'=$B$15+(E{rr}-D{rr})*$B$22*$B$6',fmt=PCT)
    put(ws,f'H{rr}',f'=B{rr}*(G{rr}-F{rr})',fmt='0.00'); put(ws,f'I{rr}',f'=SUM($H$46:H{rr})',fmt=N1)
    put(ws,f'J{rr}',f'=I{rr}*$B$29',fmt=BRL); put(ws,f'K{rr}',f'=IF(A{rr}+8<=13,"Sim","Ainda não")')
put(ws,'A59','Leitura no dia 90 (o que se vê com os dados da época)',f_b)
put(ws,'A60','Hábito até a semana 3: coortes que já completaram 3 semanas (entrada até a semana 10)'); put(ws,'B60','=SUMPRODUCT((A46:A58+3<=13)*E46:E58)/SUMPRODUCT(--(A46:A58+3<=13))',fmt=PCT)
put(ws,'A61','Retenção na semana 8: coortes que já completaram 8 semanas (entrada até a semana 5)'); put(ws,'B61','=SUMPRODUCT((A46:A58+8<=13)*G46:G58)/SUMPRODUCT(--(A46:A58+8<=13))',fmt=PCT)
put(ws,'A62','Retenção na semana 8 em regime pleno (meta, após a rampa)'); put(ws,'B62','=B25',fmt=PCT)
put(ws,'A63','Usuários salvos acumulados no dia 90 (coortes de 13 semanas)'); put(ws,'B63','=I58',fmt=N1)
for rr,t in [(60,'A meta de hábito (43%) só vale para coortes depois da rampa.'),(61,'A leitura do dia 90 fica abaixo da meta porque só 5 coortes já completaram 8 semanas.')]:
    ws[f'C{rr}'].value=t; ws[f'C{rr}'].font=f_note

# curva
sect(ws,65,'6. Curva de retenção: hoje e com a aposta (Mid-Market)')
head(ws,66,['Semana desde a entrada','Hoje (dados)','Com a aposta (projeção)'])
c0=ref['curve']
for t in range(0,21):
    rr=67+t; put(ws,f'A{rr}',t,f_b,'0')
    put(ws,f'B{rr}',f"={AN}B{c0+t}",f_link,PCT)
    put(ws,f'C{rr}',f'=IF(A{rr}<=8,B{rr}+$B$24*(1-B{rr})/(1-$B$15),B{rr}+$B$24)',fmt=PCT)
ws['E66'].value='Projeção: o ganho cresce junto com as perdas até a semana 8 e fica constante depois. Só o ponto da semana 8 vem da conta; o caminho é suposição.'; ws['E66'].font=f_note

ch=LineChart(); ch.title='Curva de retenção: usuários novos de Mid-Market'; ch.height=8.5; ch.width=18
ch.add_data(Reference(ws,min_col=2,min_row=66,max_col=3,max_row=87),titles_from_data=True)
ch.set_categories(Reference(ws,min_col=1,min_row=67,max_row=87))
ch.y_axis.scaling.min=0; ch.y_axis.scaling.max=1; ch.y_axis.number_format='0%'
ch.x_axis.title='Semanas desde a entrada'; ch.y_axis.title='Ainda usam o Copilot'
ch.series[0].graphicalProperties.line.solidFill='5B7FBF'; ch.series[1].graphicalProperties.line.solidFill='E84C8C'; ch.series[1].graphicalProperties.line.dashStyle='dash'
ch.roundedCorners=False; ch.legend.overlay=False; ch.title.overlay=False
ch.x_axis.delete=False; ch.y_axis.delete=False; ch.x_axis.title.overlay=False; ch.y_axis.title.overlay=False
ch.legend.position='b'
ws.add_chart(ch,'E68')

for w in (ws,wa):
    w.sheet_view.showGridLines=False
    w.page_setup.orientation='landscape'; w.page_setup.fitToWidth=1; w.page_setup.fitToHeight=0
    w.sheet_properties.pageSetUpPr.fitToPage=True

wb.save('/home/user/enter-case/06-entregaveis/shift-copilot-planilha-v1.xlsx')
print('ok',ref)
