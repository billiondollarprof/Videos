// films the StellaXafe practice screens at phone size: made-up data, scripted assistant, no client name
const {chromium}=require('playwright'),fs=require('fs')
;(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:430,height:932},deviceScaleFactor:2});const p=await c.newPage()
await p.addInitScript(()=>{try{localStorage.setItem('stellaxafe.theme','light')}catch{}
 window.__SCRIPT={orient:["I can see your brand guide and your tone of voice file. I can write this as a Word document.\nOFFER_INTERVIEW"],
 interview:["Who will read this report?","Got it, the board is the reader.\nINTERVIEW_COMPLETE"],
 analyse:["You want a one page report for the board, as a Word document, drawing on your brand guide.\nREADBACK_COMPLETE"],brief:["Write a one page report for the board."],generate:["# Board report\n\n## Summary\n\nSales grew this quarter.\n\n- More orders than last quarter\\n- Two new staff joined\n\n## Next step\n\nOpen the second branch."]}})
await p.goto('http://localhost:5301/?page=chat',{waitUntil:'networkidle'});await p.waitForTimeout(1500)
const d='app/f_stella';fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d,{recursive:true})
let on=true;const t0=Date.now(),T=[];const g=(async()=>{let k=0;while(on){await p.screenshot({path:`${d}/${String(k).padStart(4,'0')}.png`,animations:'allow'});T.push((Date.now()-t0)/1000);k++}})()
try{await p.waitForTimeout(600);await p.locator('textarea').first().click();await p.keyboard.type('Write a one page report for the board, as a Word document',{delay:35});await p.waitForTimeout(400);await p.keyboard.press('Enter');await p.waitForTimeout(2200)
const y=p.locator('button',{hasText:'Yes, ask what you need'}).first();if(await y.count()){await y.click();await p.waitForTimeout(2200)}
await p.locator('textarea').first().click();await p.keyboard.type('The board of directors',{delay:40});await p.keyboard.press('Enter');await p.waitForTimeout(3200);await p.locator('button',{hasText:'Go ahead with'}).first().click();await p.waitForTimeout(4500)
}catch(e){console.log('ERR',e.message.slice(0,200))}
on=false;await g;fs.writeFileSync(d+'/times.json',JSON.stringify(T));console.log(T.length,T.at(-1));await b.close()})()
