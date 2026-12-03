import sys, openpyxl
from copy import copy
from openpyxl.styles import Font, Alignment
from openpyxl.utils import get_column_letter as L
SRC, OUT = sys.argv[1], sys.argv[2]
wb=openpyxl.load_workbook(SRC); ws=wb["Dados"]
st={k:copy(ws[a]._style) for k,a in dict(title="B3",star="A5",bar="B5",text="B6",hdr="C10",label="B27",num="C27").items()}
rowbar=copy(ws.row_dimensions[5]._style)
for n in list(wb.sheetnames):
    if n!="Dados": del wb[n]
ws._cells.clear(); ws.row_dimensions.clear(); ws._images=[]; ws._charts=[]
ws.row_dimensions[1].height=10.05; ws.row_dimensions[3].height=21
ws.sheet_view.topLeftCell="A1"
for s in ws.sheet_view.selection: s.activeCell="A1"; s.sqref="A1"
ws.column_dimensions["B"].width=30
for c in "CDEFGH": ws.column_dimensions[c].width=30
ND="n.d."; MI='#,##0'; BI='0.0'
LK=lambda t,u:("__link__",t,u)

S=[]
S.append(dict(t="1. Rodadas de Investimento – Wellhub (ex-Gympass)",
 fonte="Crunchbase (líder das Series A e B); Baguete 20/01/2017; SEC – Form D de Valor Gympass I (15/07/2016); Brazil Journal 05/12/2017; SEC – Form D de Valor Gympass II (10/10/2017); comunicados da empresa (PR Newswire 12/06/2019 e 23/08/2023; Business Wire 29/06/2021); Bloomberg 12/06/2019; Forbes Brasil 12/07/2021; Reuters 29/06/2021; Bloomberg Línea 23/08/2023",
 un="US$ milhões (tamanho); US$ bilhões (valuation post-money)",
 nt="¹ Líder só em base de dados (Crunchbase), sem comunicado nem imprensa; o Atomico é confirmado como investidor antes de 2017 (Baguete, 20/01/2017), mas não em qual rodada entrou. Series A e B: nomes de agregadores; a Valor diz no próprio site ter liderado uma 'Series A' em jan/2014. Series B e C: Valor confirmada pelo Form D na SEC do veículo de coinvestimento (1ª venda 23/06/2016 e 04/10/2017), que não é o total da rodada. Series C: tamanho e valuation não divulgados. ² Series D: Atomico, General Atlantic e Valor como participantes segundo a Forbes Brasil (12/07/2021); o comunicado da empresa os cita como investidores existentes; valor e valuation segundo a Bloomberg, não confirmados pela empresa. Series E: líder segundo a Reuters. Series F: General Atlantic e Moore compraram ações de investidores antigos (secundária, fora da rodada)",
 hdr=["Series A","Series B","Series C","Series D","Series E","Series F"], rows=[
 dict(k="dt",l="Data",v=["Mai/2015","Jun/2016","Set/2017","12/06/2019","29/06/2021","23/08/2023"]),
 dict(k="vl",l="Tamanho da rodada (US$ mi)",v=[ND,ND,ND,300,220,85],f=MI),
 dict(k="ld",l="Líder",v=["Atomico ¹","Atomico ¹","General Atlantic","SoftBank Vision Fund","SoftBank","EQT Growth"]),
 dict(k="ot",l="Outros participantes",v=[ND,"Valor Capital","Valor Capital","SoftBank Latin America Fund, Atomico, General Atlantic, Valor Capital ²","General Atlantic, Moore Strategic Ventures, Kaszek, Valor Capital","Neuberger Berman"]),
 dict(k="vu",l="Valuation post-money (US$ bi)",v=[ND,ND,ND,">1,0",2.2,2.4],f=BI),
 dict(k="f1",l="Fonte primária",v=[
   ND,
   LK("SEC – Form D do veículo da Valor (jun/2016)","https://www.sec.gov/Archives/edgar/data/1678973/000167897316000002/xslFormDX01/primary_doc.xml"),
   LK("SEC – Form D do veículo da Valor (out/2017)","https://www.sec.gov/Archives/edgar/data/1715902/000171106117000009/xslFormDX01/primary_doc.xml"),
   LK("PR Newswire – comunicado da Gympass","https://www.prnewswire.com/news-releases/gympass-announces-new-funding-from-softbank-vision-fund-and-softbank-latin-america-fund-to-double-down-on-getting-corporate-employees-active-300864909.html"),
   LK("Business Wire – comunicado da Gympass","https://www.businesswire.com/news/home/20210629005049/en/Gympass-the-Largest-Corporate-Wellbeing-Platform-Doubles-Valuation-to-2.2B-as-the-World-Heads-Back-to-the-Gym"),
   LK("PR Newswire – comunicado da Gympass","https://prnewswire.com/news-releases/gympass-raises-85-million-in-series-f-funding-at-2-4-billion-valuation-strengthens-position-as-the-leading-global-corporate-wellness-platform-301907492.html")]),
 dict(k="i1",l="Imprensa",v=[
   LK("Crunchbase – Wellhub (agregador)","https://www.crunchbase.com/organization/gympass"),
   LK("Crunchbase – Series B (agregador)","https://www.crunchbase.com/funding_round/gympass-series-b--b6b2439a"),
   LK("Brazil Journal – A ambição global do Gympass","https://braziljournal.com/a-ambicao-global-do-gympass"),
   LK("Bloomberg – SoftBank Leads $300 Million Investment","https://www.bloomberg.com/news/articles/2019-06-12/softbank-leads-300-million-investment-in-brazil-s-gympass"),
   LK("Reuters – SoftBank leads round, $2.2 billion","https://investing.com/news/stock-market-news/exclusive-softbank-leads-new-funding-round-in-gympass-valuing-startup-at-22-billion-2544951"),
   LK("Bloomberg Línea – US$ 85 mi, valuation US$ 2,4 bi","https://www.bloomberglinea.com.br/startups/gympass-recebe-us-85-milhoes-em-nova-rodada-e-eleva-valuation-a-us-24-bilhoes/")]),
 dict(k="i2",l="Imprensa 2",v=[None,None,None,LK("Forbes Brasil – O Mundo dos Unicórnios: Gympass","https://forbes.com.br/forbes-tech/2021/07/o-mundo-dos-unicornios-gympass/"),None,None]),
 ]))

R={}; row=5
for s in S:
    s["bar"]=row; row+=4; row+=1
    s["hdr_r"]=row; row+=1
    for r in s["rows"]: R[r["k"]]=row; row+=1
    row+=1
def put(coord,val,style,fmt=None):
    c=ws[coord]; c.value=val; c._style=copy(st[style])
    if fmt: c.number_format=fmt
    return c
put("B3","Backup Rodadas de Investimento Wellhub","title")
for s in S:
    b=s["bar"]; ws.row_dimensions[b]._style=copy(rowbar)
    put(f"A{b}","*","star"); put(f"B{b}",s["t"]+" ","bar")
    put(f"B{b+1}","Fonte: "+s["fonte"],"text")
    put(f"B{b+2}","Unidade de Medida (a não ser que indicado): "+s["un"],"text")
    put(f"B{b+3}","Notas: "+s["nt"],"text")
    for i,h in enumerate(s["hdr"]): put(f"{L(3+i)}{s['hdr_r']}",h,"hdr")
    for r in s["rows"]:
        n=R[r["k"]]; c=put(f"B{n}",r["l"],"label"); c.alignment=Alignment(wrap_text=True,vertical="center")
        for i,v in enumerate(r["v"]):
            if v is None: continue
            col=L(3+i)
            if callable(v): v=v(col,R)
            if isinstance(v,tuple):
                c=put(f"{col}{n}",v[1],"num"); c.hyperlink=v[2]
                c.font=Font(name="Calibri",sz=8,color="0563C1",underline="single")
            else:
                c=put(f"{col}{n}",v,"num",r.get("f") if isinstance(v,(int,float)) or str(v).startswith("=") else None)
            c.alignment=Alignment(horizontal="center",vertical="center",wrap_text=True)
wb.save(OUT); print("ate linha",row)
