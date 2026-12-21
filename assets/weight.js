function barTotals(rows, waste) {
  if (!rows.length || !Number.isFinite(waste) || waste<0 || waste>100) return null;
  let qty=0,length=0,net=0;
  for(const [rate,each,count] of rows) {
    if(!Number.isFinite(rate)||rate<=0||!Number.isFinite(each)||each<.001||each>10000||
       !Number.isInteger(count)||count<1||count>1000000) return null;
    qty+=count; length+=each*count; net+=rate*each*count;
  }
  const extra=net*waste/100;
  return {qty,length,net,extra,total:net+extra};
}
if (typeof module!=='undefined') module.exports=barTotals;
if (typeof document!=='undefined') {
  const box=document.querySelector('#calculator');
  const lines=box.querySelector('#bar-lines'), template=lines.firstElementChild.cloneNode(true);
  const allowance=box.querySelector('#bar-waste'), warning=box.querySelector('#bar-warning');
  const he=document.documentElement.lang.startsWith('he');
  const units=he?['מ׳','ק״ג','ק״ג למטר']:['ft','lb','lb/ft'];
  const fmt=(v,n=2)=>v.toLocaleString('en-US',{maximumFractionDigits:v>0&&v<.01?6:n});
  const measure=(v,u,n=2)=>fmt(v,n)+' '+units[u];
  function refresh(){
    const rows=Array.from(lines.children,(row,i)=>{
      const [size,len,count,remove]=row.querySelectorAll('select,input,button');
      const rate=Number(size.value),l=len.valueAsNumber,k=count.valueAsNumber;
      const ok=len.validity.valid&&count.validity.valid;
      [len,count].forEach(field=>field.setAttribute('aria-invalid',String(!field.validity.valid)));
      remove.disabled=lines.children.length===1;
      remove.setAttribute('aria-label',(he?'מחיקת שורה ':'Remove row ')+(i+1));
      row.querySelector('.bar-breakdown').textContent=ok?measure(rate,2,3)+'  ·  '+measure(l*k,0,3)+'  ·  '+measure(l*k*rate,1):'';
      return [rate,l,k];
    });
    const result=barTotals(rows,allowance.valueAsNumber);
    allowance.setAttribute('aria-invalid',String(!allowance.validity.valid));
    for(const key of ['qty','length','net','extra','total']){
      box.querySelector('#bar-'+key).textContent=!result?'—':key==='qty'?fmt(result.qty):measure(result[key],key==='length'?0:1,key==='length'?3:2);
    }
    warning.hidden=!!result;
    warning.textContent=result?'':he?'אורך בין 0.001 ל־10,000, כמות שלמה מ־1 עד מיליון ופחת בין 0% ל־100%.':'Use a length of 0.001–10,000, a whole count of 1–1,000,000 and 0–100% waste.';
  }
  box.addEventListener('input',refresh);
  box.addEventListener('change',refresh);
  box.addEventListener('click',e=>{
    const button=e.target.closest('button');
    if(!button)return;
    if(button.id==='bar-add'){
      const row=template.cloneNode(true);
      row.querySelector('.bar-l').value='';
      row.querySelector('.bar-n').value='1';
      lines.append(row);row.querySelector('select').focus();
    } else if(button.id==='bar-reset'){
      lines.replaceChildren(template.cloneNode(true));allowance.value='0';
    } else if(button.matches('.bar-remove')&&lines.children.length>1){
      button.closest('.bar-line').remove();box.querySelector('#bar-add').focus();
    }
    refresh();
  });
  refresh();
}
