/** @OnlyCurrentDoc */
// 2027년 1–2월 전용 배포 준비본. 아직 업로드·실행·배포하지 않음.
// 기존 11–12월 Code.gs를 덮어쓰지 말고 별도 Apps Script 프로젝트에 배포할 것.
// 승인 후 대상 스프레드시트에 바인딩하고 SHEET_NAME 탭을 준비한다.
const SHEET_NAME = '검수_2027_01-02_KR';
const BOOKS = ['kr2701_low','kr2701_high','kr2701_teen','kr2701_young'];
const MAX_SPREAD = 62; // 0부터 시작: 124면 = 단면 2개 + 61펼침 = 63개
const STATES = ['ok','fix','memo'];
const HEADERS = ['id','at','name','book','spread','st','text','token'];

function sheet_() {
  const sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(SHEET_NAME);
  if (!sh) throw new Error('missing_issue_sheet');
  return sh;
}
function plain_(s,max) {
  s=String(s==null?'':s).slice(0,max);
  return /^[=+\-@]/.test(s)?"'"+s:s;
}
function notes_() {
  const sh=sheet_(), n=sh.getLastRow()-1;
  if(n<1)return [];
  return sh.getRange(2,1,n,7).getValues().filter(r=>BOOKS.indexOf(String(r[3]))>=0).map(r=>({id:String(r[0]),at:Number(r[1]),name:String(r[2]),book:String(r[3]),spread:Number(r[4]),st:String(r[5]),text:String(r[6])}));
}
function json_(o){return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);}
function doGet(){try{return json_({ok:true,issue:'2027-01-02',notes:notes_()});}catch(e){return json_({ok:false,error:String(e.message||e)});}}
function doPost(e) {
  const lock=LockService.getScriptLock();lock.waitLock(10000);
  try {
    const d=JSON.parse(e.postData.contents),token=String(d.token||'').slice(0,64);
    if(!token)return json_({ok:false,error:'token'});
    if(d.action==='add'){
      const name=String(d.name||'').trim(),spread=Number(d.spread);
      if(!name||BOOKS.indexOf(d.book)<0||STATES.indexOf(d.st)<0||!Number.isInteger(spread)||spread<0||spread>MAX_SPREAD)return json_({ok:false,error:'invalid'});
      const id=Utilities.getUuid().slice(0,8)+Date.now().toString(36);
      sheet_().appendRow([id,Date.now(),plain_(name,40),d.book,spread,d.st,plain_(d.text,2000),token]);
      return json_({ok:true,id,notes:notes_()});
    }
    if(d.action==='delete'){
      const sh=sheet_(),n=sh.getLastRow()-1;
      if(n>=1){const rows=sh.getRange(2,1,n,8).getValues();for(let i=rows.length-1;i>=0;i--){if(BOOKS.indexOf(String(rows[i][3]))>=0&&String(rows[i][0])===String(d.id)&&String(rows[i][7])===token){sh.deleteRow(i+2);break;}}}
      return json_({ok:true,notes:notes_()});
    }
    return json_({ok:false,error:'action'});
  }catch(e){return json_({ok:false,error:String(e.message||e)});}finally{lock.releaseLock();}
}
// 사용자 승인 후에만 수동 실행하는 초기화. 기존 탭·11–12월 기록은 변경하지 않는다.
function setupIssueSheetAfterApproval(){
  const ss=SpreadsheetApp.getActiveSpreadsheet();
  if(ss.getSheetByName(SHEET_NAME))throw new Error('issue_sheet_already_exists');
  const sh=ss.insertSheet(SHEET_NAME);sh.appendRow(HEADERS);sh.setFrozenRows(1);
}
