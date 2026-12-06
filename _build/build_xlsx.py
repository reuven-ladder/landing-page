import sys; sys.path.insert(0,'.')
import pathlib
from sample_data import ROWS, PROJECT, STATUS_HE
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
F=Font(name='Arial',size=10); B=Font(name='Arial',size=10,bold=True); H=Font(name='Arial',size=13,bold=True)
G=Font(name='Arial',size=10,color='008000')
HEAD=PatternFill('solid',fgColor='EEF3FF'); CHG=PatternFill('solid',fgColor='FFF6D2'); ASK=PatternFill('solid',fgColor='E3EBFF')
thin=Side(style='thin',color='CCCCCC'); BD=Border(bottom=thin)
W=Alignment(wrap_text=True,vertical='top',horizontal='right'); WL=Alignment(wrap_text=True,vertical='top',horizontal='left')
wb=Workbook()
def sheet(ws,title,cols,widths):
    ws.sheet_view.rightToLeft=True
    ws['A1']=title; ws['A1'].font=H
    ws['A2']=PROJECT['name']+' · '+PROJECT['phase']+'. דוגמה להמחשה, לא פרויקט של לקוח. Ladder · getladder.ai'; ws['A2'].font=Font(name='Arial',size=9,color='666666')
    for i,(c,w) in enumerate(zip(cols,widths),1):
        cell=ws.cell(row=4,column=i,value=c); cell.font=B; cell.fill=HEAD; cell.alignment=W
        ws.column_dimensions[cell.column_letter].width=w
    ws.freeze_panes='A5'
num=lambda s: float(s.replace(',',''))
# calc sheet first (BOQ quantities link to it)
cs=wb.active; cs.title='חישובי כמויות'
sheet(cs,'חישובי כמויות',['סעיף','תיאור','גיליון','מהדורה','חישוב','כמות','יח׳','סטטוס בבדיקה','הערת הבודק/ת'],[13,40,10,11,46,10,7,16,55])
calcrow={}
for i,r in enumerate(ROWS,5):
    vals=[r['code'],r['title'],r['sheet'],r['rev'],r['calc'],num(r['qty']),r['unit'],STATUS_HE[r['status']],r['review']]
    for j,v in enumerate(vals,1):
        c=cs.cell(row=i,column=j,value=v); c.font=F; c.alignment=WL if j==5 else W; c.border=BD
    cs.cell(row=i,column=6).number_format='#,##0'
    calcrow[r['id']]=i
    if r['status']=='chg':
        cs.cell(row=i,column=9).comment=None
# BOQ
ws=wb.create_sheet('כתב כמויות',0)
sheet(ws,'כתב כמויות (קטע)',['סעיף','תיאור','יח׳','כמות','מקור','הערה'],[13,58,7,11,24,40])
row=5; chap=None
for r in ROWS:
    if r['ch']!=chap:
        chap=r['ch']; c=ws.cell(row=row,column=1,value='פרק '+chap); c.font=B; row+=1
    vals=[r['code'],r['title'],r['unit'],f"='חישובי כמויות'!F{calcrow[r['id']]}",r['ref'],
          ('תוקן בבדיקה: '+r['qty_before']+' → '+r['qty']) if r['status']=='chg' else ('ראו שאלת הבהרה 4' if r['status']=='ask' else r['note'])]
    for j,v in enumerate(vals,1):
        c=ws.cell(row=row,column=j,value=v); c.font=G if j==4 else F; c.alignment=W; c.border=BD
        if r['status']=='chg': c.fill=CHG
        if r['status']=='ask': c.fill=ASK
    ws.cell(row=row,column=4).number_format='#,##0'
    row+=1
ws.cell(row=row+1,column=1,value='הכמויות מקושרות לגיליון "חישובי כמויות" (טקסט ירוק). כתב ללא מחירים; בהזמנה מתומחרת נוספות עמודות מחיר יחידה וסה״כ.').font=Font(name='Arial',size=9,color='666666')
# questions
q=wb.create_sheet('שאלות הבהרה')
sheet(q,'שאלות הבהרה',['מס׳','שאלה','מסמכים','סעיפים מושפעים','סטטוס'],[6,70,22,16,14])
for j,v in enumerate([4,'המפרט המיוחד (סעיף 05.04) דורש איטום גג בשתי שכבות יריעות ביטומניות, ופרט 2 בגיליון A-512 מראה שכבה אחת. מה המפרט המחייב?','מפרט 05.04 · A-512','05.04.0010','פתוחה'],1):
    c=q.cell(row=5,column=j,value=v); c.font=F; c.alignment=W
# assumptions
a=wb.create_sheet('הנחות')
sheet(a,'הנחות',['סעיף','הנחה'],[13,90])
k=5
for r in ROWS:
    if r['note']:
        for j,v in enumerate([r['code'],r['note']],1):
            c=a.cell(row=k,column=j,value=v); c.font=F; c.alignment=W
        k+=1
wb.save(str(pathlib.Path(__file__).resolve().parent.parent)+'/he/sample/ladder-boq-sample-he.xlsx')
