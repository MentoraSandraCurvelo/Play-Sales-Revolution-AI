import datetime as dt, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
OUT=sys.argv[1]
EMP='Ingeniería Andina SAS (empresa de ejemplo, datos ficticios)'
RED='D4141C'; BLK='141414'
hdr=Font(bold=True,color='FFFFFF'); hfill=PatternFill('solid',fgColor=BLK)
tfont=Font(bold=True,size=14,color=RED)
money='#,##0;[Red]-#,##0'
def sheet(ws,title,cols,rows,widths):
    ws['A1']=title; ws['A1'].font=tfont
    ws['A2']=EMP; ws['A2'].font=Font(italic=True,color='666666')
    for i,c in enumerate(cols,1):
        x=ws.cell(row=4,column=i,value=c); x.font=hdr; x.fill=hfill; x.alignment=Alignment(horizontal='center',wrap_text=True)
    for r,row in enumerate(rows,5):
        for i,v in enumerate(row,1):
            x=ws.cell(row=r,column=i,value=v)
            if isinstance(v,(int,float)): x.number_format=money
            if isinstance(v,dt.date): x.number_format='DD/MM/YYYY'
    for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
    ws.freeze_panes='A5'
D=lambda d:dt.date(2026,11,d)
# ---------- CONCILIACIÓN ----------
SI=385_420_000
common=[ # fecha, desc, ref, valor (+ entra, - sale)
(3,'Pago nómina quincenal','NOM-1101',-96_400_000),(4,'Cobro factura FE-2231 Proyecto Embalse Norte','FE-2231',128_500_000),
(5,'Pago seguridad social octubre','PILA-10',-31_250_000),(6,'Pago proveedor Combustibles del Valle','CE-4410',-6_870_000),
(9,'Anticipo Proyecto Línea 230 kV Andes','ANT-0087',210_000_000),(10,'Pago arriendo oficina Medellín','CE-4411',-9_800_000),
(11,'Pago alquiler embarcación batimetría','CE-4412',-23_600_000),(12,'Pago retención en la fuente octubre','DIAN-350',-18_940_000),
(13,'Cobro factura FE-2236 Subestación Caribe','FE-2236',76_200_000),(16,'Pago honorarios ingeniero especialista','CE-4413',-14_300_000),
(17,'Pago viáticos campo Proyecto Embalse Norte','LEG-0311',-8_450_000),(18,'Pago nómina quincenal','NOM-1102',-96_400_000),
(19,'Pago licencias software topográfico','CE-4415',-11_200_000),(20,'Cobro factura FE-2240 Embalse Norte','FE-2240',94_800_000),
(23,'Pago mantenimiento ecosonda','CE-4416',-7_350_000),(24,'Pago póliza de cumplimiento Línea 230 kV','CE-4417',-5_920_000),
(25,'Pago legalización anticipo campo Subestación Caribe','LEG-0315',-6_180_000),(26,'Cobro factura FE-2244 Línea 230 kV Andes','FE-2244',58_300_000),
(27,'Pago servicios públicos oficina','CE-4419',-2_430_000),(27,'Pago proveedor Laboratorio de Suelos SAS','CE-4420',-16_750_000),
]
transp=(24,'Pago proveedor Equipos Hidrográficos','CE-4418')  # banco 12.540.000, libros 12.450.000
lib_only=[(30,'Pago proveedor Topografía GPS SAS (transferencia programada)','CE-4421',-18_750_000),
          (30,'Consignación cliente Subestación Caribe FE-2247','RC-0912',42_300_000),
          (10,'Pago arriendo oficina Medellín','CE-4411',-9_800_000)]  # duplicado
ban_only=[(30,'Comisiones bancarias del mes','',-385_000),(30,'GMF 4x1000 del mes','',-1_284_600),
          (30,'Rendimientos financieros','',214_300),(21,'Transferencia recibida NIT 900.457.118 sin referencia','',7_850_000)]
banco=[(D(d),desc,ref,v) for d,desc,ref,v in common]+[(D(transp[0]),transp[1],transp[2],-12_540_000)]+[(D(d),desc,ref,v) for d,desc,ref,v in ban_only]
libros=[(D(d),desc,ref,v) for d,desc,ref,v in common]+[(D(transp[0]),transp[1],transp[2],-12_450_000)]+[(D(d),desc,ref,v) for d,desc,ref,v in lib_only]
banco.sort(key=lambda x:x[0]); libros.sort(key=lambda x:(x[0],x[2]))
def withbal(rows):
    s=SI;out=[]
    for f,de,re,v in rows:
        s+=v; out.append((f,de,re,v if v>0 else None,-v if v<0 else None,s))
    return out,s
bR,SB=withbal(banco); lR,SL=withbal(libros)
wb=Workbook(); ws=wb.active; ws.title='Extracto banco'
sheet(ws,'Extracto bancario · Cuenta corriente 0457 · Noviembre 2026',['Fecha','Descripción','Referencia','Créditos (entra)','Débitos (sale)','Saldo'],
      [(D(1),'Saldo inicial','',None,None,SI)]+bR,[12,55,14,18,18,18])
ws2=wb.create_sheet('Auxiliar contable')
sheet(ws2,'Libro auxiliar cuenta 111005 Bancos · Noviembre 2026',['Fecha','Detalle','Comprobante','Débito (entra)','Crédito (sale)','Saldo'],
      [(D(1),'Saldo inicial','',None,None,SI)]+lR,[12,55,14,18,18,18])
wb.save(OUT+'/1-conciliacion-noviembre-DATOS.xlsx')
# key
wb=Workbook(); ws=wb.active; ws.title='Respuesta'
rows=[('Saldo según extracto bancario 30 nov',SB,''),
('(+) Consignación en tránsito: RC-0912 Subestación Caribe, 30 nov (el banco la abona en diciembre)',42_300_000,'Partida en tránsito'),
('(−) Transferencia en tránsito: CE-4421 Topografía GPS SAS, 30 nov',-18_750_000,'Partida en tránsito'),
('Saldo bancario ajustado',SB+42_300_000-18_750_000,''),
('',None,''),
('Saldo según libros 30 nov',SL,''),
('(−) Comisiones bancarias no registradas',-385_000,'Registrar en libros'),
('(−) GMF 4x1000 no registrado',-1_284_600,'Registrar en libros'),
('(+) Rendimientos financieros no registrados',214_300,'Registrar en libros'),
('(+) Transferencia NIT 900.457.118 sin identificar (21 nov)',7_850_000,'Identificar cliente con cartera y registrar'),
('(+) Pago arriendo CE-4411 registrado dos veces',9_800_000,'Anular el duplicado'),
('(−) Error de digitación CE-4418: libros 12.450.000, banco 12.540.000',-90_000,'Corregir el valor en libros'),
('Saldo en libros ajustado',SL-385_000-1_284_600+214_300+7_850_000+9_800_000-90_000,''),
('',None,''),
('Diferencia final (debe ser 0)',None,'')]
adjB=SB+42_300_000-18_750_000; adjL=SL-385_000-1_284_600+214_300+7_850_000+9_800_000-90_000
rows[-1]=('Diferencia final (debe ser 0)',adjB-adjL,'')
sheet(ws,'Conciliación resuelta · SOLO PARA SANDRA (no mostrar antes de la demo)',['Concepto','Valor','Acción'],rows,[75,18,42])
wb.save(OUT+'/1-conciliacion-noviembre-RESPUESTA.xlsx')
print('banco',SB,'libros',SL,'dif',adjB-adjL)
# ---------- FLUJO 13 SEMANAS ----------
W0=dt.date(2026,12,7); weeks=[W0+dt.timedelta(7*i) for i in range(13)]
SALDO0=360_000_000
cxc=[('Proyecto Embalse Norte','FE-2251','Hito 3: informe batimétrico',dt.date(2026,12,10),145_000_000,'Normal, paga a 30 días'),
('Subestación Caribe','FE-2253','Estudio de suelos',dt.date(2026,12,18),88_400_000,'Suele pagar 2 semanas tarde'),
('Línea 230 kV Andes','FE-2255','Hito 1: topografía del corredor',dt.date(2026,12,23),132_000_000,'Normal'),
('Proyecto Embalse Norte','FE-2258','Hito 4: modelación hidráulica',dt.date(2027,1,22),160_000_000,'Normal, paga a 30 días'),
('Subestación Caribe','FE-2260','Diseño de cimentaciones',dt.date(2027,1,29),96_000_000,'Suele pagar 2 semanas tarde'),
('Línea 230 kV Andes','FE-2262','Hito 2: estudio de servidumbres',dt.date(2027,2,12),118_000_000,'Normal'),
('Proyecto Embalse Norte','FE-2265','Hito 5: entrega final',dt.date(2027,2,26),190_000_000,'Normal')]
cxp=[('Nómina quincenal','Todos',dt.date(2026,12,15),96_400_000),('Prima de servicios (diciembre)','Todos',dt.date(2026,12,18),92_000_000),
('Nómina quincenal','Todos',dt.date(2026,12,30),96_400_000),('Seguridad social diciembre','Todos',dt.date(2027,1,8),31_250_000),
('Retención en la fuente diciembre','Todos',dt.date(2027,1,15),19_800_000),('Nómina quincenal','Todos',dt.date(2027,1,15),98_900_000),
('Alquiler embarcación batimetría','Proyecto Embalse Norte',dt.date(2026,12,11),23_600_000),('Laboratorio de suelos','Subestación Caribe',dt.date(2026,12,22),28_400_000),
('Intereses de cesantías','Todos',dt.date(2027,1,29),11_200_000),('Consignación cesantías al fondo','Todos',dt.date(2027,2,12),93_000_000),
('IVA bimestre nov-dic','Todos',dt.date(2027,1,20),64_500_000),('Nómina quincenal','Todos',dt.date(2027,1,29),98_900_000),
('Arriendo oficina','Todos',dt.date(2027,1,8),9_800_000),('Arriendo oficina','Todos',dt.date(2027,2,8),9_800_000),
('Seguridad social enero','Todos',dt.date(2027,2,8),32_100_000),('Nómina quincenal','Todos',dt.date(2027,2,12),98_900_000),
('Retención en la fuente enero','Todos',dt.date(2027,2,15),17_600_000),('Nómina quincenal','Todos',dt.date(2027,2,26),98_900_000),
('Viáticos campo','Línea 230 kV Andes',dt.date(2027,1,12),24_000_000),('Alquiler embarcación batimetría','Proyecto Embalse Norte',dt.date(2027,1,14),23_600_000)]
wb=Workbook(); ws=wb.active; ws.title='Cartera por cobrar'
sheet(ws,'Cartera por cobrar · fechas de pago esperadas',['Proyecto','Factura','Concepto','Fecha esperada de pago','Valor','Comportamiento del cliente'],cxc,[26,10,34,16,16,32])
ws2=wb.create_sheet('Cuentas por pagar')
sheet(ws2,'Cuentas por pagar y obligaciones',['Concepto','Proyecto','Fecha de pago','Valor'],cxp,[36,26,14,16])
ws3=wb.create_sheet('Parámetros')
sheet(ws3,'Parámetros del flujo',['Parámetro','Valor'],[('Saldo disponible en bancos al 6 dic 2026 (todas las cuentas)',SALDO0),('Caja mínima de operación definida por la gerencia',150_000_000),('Semana 1 inicia',W0)],[46,20])
wb.save(OUT+'/2-flujo-caja-13-semanas-DATOS.xlsx')
# key with realistic delay for Subestación Caribe (+14 days)
def wk(d):
    i=(d-W0).days//7; return i if 0<=i<13 else None
inn=[0]*13; out=[0]*13
for p,f,c,d,v,comp in cxc:
    dd=d+dt.timedelta(14) if 'tarde' in comp else d
    i=wk(dd); 
    if i is not None: inn[i]+=v
for c,p,d,v in cxp:
    i=wk(d)
    if i is not None: out[i]+=v
s=SALDO0; rows=[]; low=None
for i in range(13):
    ini=s; s=s+inn[i]-out[i]
    flag='⭕ Por debajo de la caja mínima' if s<150_000_000 else ''
    if flag and low is None: low=i
    rows.append((f'Semana {i+1}',weeks[i],ini,inn[i],out[i],s,flag))
wb=Workbook(); ws=wb.active; ws.title='Flujo resuelto'
sheet(ws,'Flujo de caja 13 semanas resuelto · SOLO PARA SANDRA',['Semana','Inicia','Saldo inicial','Entradas','Salidas','Saldo final','Alerta'],rows,[12,12,18,18,18,18,32])
ws['I4']='Nota: Subestación Caribe se proyecta 14 días después de la fecha de factura, porque suele pagar tarde.'
wb.save(OUT+'/2-flujo-caja-13-semanas-RESPUESTA.xlsx')
for r in rows: print(r[0],r[1],f'{r[5]:,}',r[6])
