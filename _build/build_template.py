from openpyxl import Workbook
import pathlib
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
F=Font(name='Arial',size=10); B=Font(name='Arial',size=10,bold=True); H=Font(name='Arial',size=14,bold=True)
IN=Font(name='Arial',size=10,color='0000FF'); GR=Font(name='Arial',size=10,color='008000',bold=True); S=Font(name='Arial',size=9,color='666666')
HEAD=PatternFill('solid',fgColor='1A1A1A'); CH=PatternFill('solid',fgColor='EEF3FF'); SUB=PatternFill('solid',fgColor='F1EFE7'); YEL=PatternFill('solid',fgColor='FFF6D2')
thin=Side(style='thin',color='CCCCCC'); BD=Border(bottom=thin)
R=Alignment(horizontal='right',vertical='top',wrap_text=True)
CH_LIST=[("00","מוקדמות"),("01","עבודות עפר"),("02","עבודות בטון יצוק באתר"),("03","מוצרי בטון טרום"),("04","עבודות בנייה"),("05","עבודות איטום"),("06","נגרות אומן ומסגרות פלדה"),("07","מתקני תברואה"),("08","מתקני חשמל"),("09","עבודות טיח"),("10","עבודות ריצוף וחיפוי"),("11","עבודות צביעה"),("12","עבודות אלומיניום"),("14","עבודות אבן"),("15","מתקני מיזוג אוויר"),("17","מעליות"),("19","מסגרות חרש"),("22","רכיבים מתועשים בבניין"),("40","פיתוח האתר")]
wb=Workbook(); ws=wb.active; ws.title='כתב כמויות'; ws.sheet_view.rightToLeft=True
ws['A1']='תבנית כתב כמויות'; ws['A1'].font=H
ws['A2']='שם הפרויקט:'; ws['A2'].font=B; ws['B2'].font=IN; ws['B2'].fill=YEL
ws['A3']='מקרא: תאים בצבע צהוב ובטקסט כחול ממלאים. עמודת "סה״כ" והסיכומים מחושבים בנוסחה. שורה 02.01.0010 היא דוגמה, אפשר למחוק. שמות הפרקים לפי המפרט הכללי; בדקו מול המהדורות שבתוקף במכרז.'
ws['A3'].font=S; ws.merge_cells('A3:I3'); ws['A3'].alignment=R; ws.row_dimensions[3].height=30
cols=['סעיף','תיאור','יחידה','כמות','מחיר יחידה (₪)','סה״כ (₪)','מקור (גיליון / מפרט)','הנחה או הערה','שאלת הבהרה']
widths=[13,52,8,11,14,15,22,30,14]
for i,(c,w) in enumerate(zip(cols,widths),1):
    x=ws.cell(row=5,column=i,value=c); x.font=Font(name='Arial',size=10,bold=True,color='FFFFFF'); x.fill=HEAD; x.alignment=R
    ws.column_dimensions[x.column_letter].width=w
ws.freeze_panes='A6'
dv=DataValidation(type='list',formula1='"מ״ר,מ״ק,מ״א,יח׳,קומפלט,טון,ק״ג,שעה"',allow_blank=True); ws.add_data_validation(dv)
r=6; subs=[]
for code,name in CH_LIST:
    c=ws.cell(row=r,column=1,value=f'פרק {code}'); c.font=B; c.fill=CH
    d=ws.cell(row=r,column=2,value=name); d.font=B; d.fill=CH
    for j in range(3,10): ws.cell(row=r,column=j).fill=CH
    start=r+1
    for k in range(3):
        rr=start+k
        for j in (1,2,3,4,5,7,8,9):
            cc=ws.cell(row=rr,column=j); cc.font=IN; cc.fill=YEL; cc.alignment=R; cc.border=BD
        ws.cell(row=rr,column=6,value=f'=IF(OR(D{rr}="",E{rr}=""),"",D{rr}*E{rr})').font=F
        ws.cell(row=rr,column=4).number_format='#,##0.00'; ws.cell(row=rr,column=5).number_format='#,##0.00'; ws.cell(row=rr,column=6).number_format='#,##0'
        dv.add(f'C{rr}')
        if code=='02' and k==0:
            for j,v in [(1,'02.01.0010'),(2,'רפסודת יסוד מבטון ב-30, עובי 80 ס״מ'),(3,'מ״ק'),(4,512),(5,None),(7,'S-102 · מפרט 02'),(8,'ברזל זיון בסעיף נפרד'),(9,'')]:
                ws.cell(row=rr,column=j,value=v)
    end=start+2; sr=end+1
    ws.cell(row=sr,column=2,value=f'סה״כ פרק {code}').font=B
    t=ws.cell(row=sr,column=6,value=f'=SUM(F{start}:F{end})'); t.font=B; t.number_format='#,##0'
    for j in range(1,10): ws.cell(row=sr,column=j).fill=SUB
    subs.append((code,name,sr)); r=sr+2
# summary
sm=wb.create_sheet('ריכוז'); sm.sheet_view.rightToLeft=True
sm['A1']='ריכוז לפי פרקים'; sm['A1'].font=H
for i,(c,w) in enumerate(zip(['פרק','שם הפרק','סה״כ (₪)'],[10,34,16]),1):
    x=sm.cell(row=3,column=i,value=c); x.font=Font(name='Arial',size=10,bold=True,color='FFFFFF'); x.fill=HEAD
    sm.column_dimensions[x.column_letter].width=w
for i,(code,name,sr) in enumerate(subs,4):
    sm.cell(row=i,column=1,value=code).font=F; sm.cell(row=i,column=2,value=name).font=F
    c=sm.cell(row=i,column=3,value=f"='כתב כמויות'!F{sr}"); c.font=Font(name='Arial',size=10,color='008000'); c.number_format='#,##0'
last=3+len(subs)
sm.cell(row=last+1,column=2,value='סה״כ').font=B
t=sm.cell(row=last+1,column=3,value=f'=SUM(C4:C{last})'); t.font=B; t.number_format='#,##0'
# questions + assumptions
for title,cols2,w2 in [('שאלות הבהרה',['מס׳','שאלה','מסמכים','סעיפים מושפעים','תאריך','תשובה','סטטוס'],[6,60,22,16,12,40,12]),('הנחות',['סעיף','הנחה','מקור או סיבה'],[13,70,30])]:
    q=wb.create_sheet(title); q.sheet_view.rightToLeft=True
    q['A1']=title; q['A1'].font=H
    for i,(c,w) in enumerate(zip(cols2,w2),1):
        x=q.cell(row=3,column=i,value=c); x.font=Font(name='Arial',size=10,bold=True,color='FFFFFF'); x.fill=HEAD; q.column_dimensions[x.column_letter].width=w
        for rr in range(4,14): q.cell(row=rr,column=i).fill=YEL; q.cell(row=rr,column=i).font=IN
foot=wb.create_sheet('אודות'); foot.sheet_view.rightToLeft=True
foot['A1']='תבנית כתב כמויות מאת Ladder, משרד כמאות'; foot['A1'].font=B
foot['A2']='לכתב כמויות שלם לפרויקט שלכם: getladder.ai/he/boq'; foot['A2'].font=F
foot.column_dimensions['A'].width=70
wb.save(str(pathlib.Path(__file__).resolve().parent.parent)+'/he/sample/ladder-boq-template-he.xlsx')
