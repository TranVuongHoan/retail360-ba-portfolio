import sys,json,subprocess;sys.path.insert(0,'.')
from p9data import *
import chat9
o=load('orders',['delivered_ts','dispatch_ts','release_ts','ready_for_collect_ts'])
def status(r):
    if r.cancelled_after_payment==1:return 'CANCELLED'
    if pd.notna(r.delivered_ts):return 'DELIVERED'
    if r.channel=='Click and collect' and pd.notna(r.ready_for_collect_ts):return 'READY'
    if pd.notna(r.dispatch_ts):return 'DISPATCHED'
    if pd.notna(r.release_ts):return 'RELEASED'
    return 'PAID'
o['st']=o.apply(status,axis=1)
print(o.st.value_counts().to_dict())
samp=pd.concat([o[o.st==s].sample(min(2,(o.st==s).sum()),random_state=9) for s in ['DELIVERED','DISPATCHED','READY','RELEASED','PAID','CANCELLED'] if (o.st==s).any()])
ORD={r.order_id:dict(status=r.st,promised=str(r.promised_date)[:10],channel=r.channel) for r in samp.itertuples()}
json.dump(ORD,open('chat_orders.json','w'))
html='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Retail360 chatbot prototype</title><style>
body{font-family:Segoe UI,Arial,sans-serif;background:#f3f2f1;margin:0;padding:16px}#w{max-width:420px;margin:auto;background:#fff;border-radius:8px;box-shadow:0 2px 6px #0003;display:flex;flex-direction:column;height:560px}
#h{background:#1f3864;color:#fff;padding:10px;border-radius:8px 8px 0 0}#h small{display:block;color:#ffe08a}#log{flex:1;overflow:auto;padding:10px}.m{margin:6px 0;padding:8px 10px;border-radius:10px;max-width:80%}.b{background:#eef2f9}.u{background:#1f3864;color:#fff;margin-left:auto}
#f{display:flex;padding:8px;border-top:1px solid #ddd}#f input{flex:1;padding:8px}.chip{display:inline-block;border:1px solid #1f3864;color:#1f3864;border-radius:14px;padding:3px 10px;margin:3px;cursor:pointer;font-size:13px}</style></head><body>
<div id="w"><div id="h">Retail360 Help (prototype)<small>MOCK-UP for a deferred feature (CR-02). Rule-based; synthetic orders; not Copilot Studio. Messages marked [placeholder] are not approved wording.</small></div><div id="log"></div><form id="f"><input id="t" autocomplete="off" placeholder="Type a message"><button>Send</button></form></div>
<script>
const TOPICS1=__TOPICS1__,TOPICS=__TOPICS__,ORDERS=__ORDERS__;const STOP=new Set('the a an is my i to of it you me for on in at do can this that and was be please'.split(' '));
const tok=s=>(s.toLowerCase().match(/[a-z0-9']+/g)||[]).filter(w=>!STOP.has(w)).map(w=>w.replace(/(ing|ed|s)$/,''));
function route(u,TT=TOPICS){let best=null,bs=0,second=0;for(const [k,t] of Object.entries(TT)){let s=0;const ut=new Set(tok(u));for(const p of t.phrases){const pt=tok(p);if(!pt.length)continue;const hit=pt.filter(w=>ut.has(w)).length/pt.length;s=Math.max(s,hit)}
 if(s>bs){second=bs;bs=s;best=k}else if(s>second)second=s}
 return bs>=0.6?best:'fallback'}
window.route=route;window.routeV1=u=>route(u,TOPICS1);window.LOG=[];let S=null,miss=0;const log=document.getElementById('log');
function say(t,c='b'){const d=document.createElement('div');d.className='m '+c;d.innerHTML=t;log.appendChild(d);log.scrollTop=log.scrollHeight}
function end(outcome,topic){window.LOG.push({session:window.SID,topic:topic||(S&&S.topic)||'none',outcome,turns:window.TURNS});S=null}
function start(){window.SID=(window.SID||0)+1;window.TURNS=0;miss=0;S=null}start();
say('Hi, I can help with orders, stock problems and returns. [placeholder wording]<br><span class="chip" data-s="where is my order">Where is my order</span><span class="chip" data-s="return an item">Return or refund</span><span class="chip" data-s="talk to a person">Talk to a person</span>');
function handoff(why){say('I am passing you to a team member with what you told me ('+why+'). [placeholder]');end('escalated')}
function lookup(on){const m=on.toUpperCase().match(/SO-\\d{6}/);return m?{id:m[0],o:ORDERS[m[0]]}:null}
function answerStatus(o,id){const s=o.status;
 if(s=='DELIVERED')return 'Order '+id+' shows as delivered.';if(s=='DISPATCHED')return 'Order '+id+' is on its way; promised date '+o.promised+'.';if(s=='READY')return 'Order '+id+' is ready to collect in store.';
 if(s=='RELEASED'||s=='PAID')return 'Order '+id+' is being prepared; promised date '+o.promised+'.';return 'Order '+id+' was cancelled.'}
function handle(u){window.TURNS++;
 if(S&&S.ask=='order'){const r=lookup(u);if(!r){S.tries=(S.tries||0)+1;if(S.tries>=2){return handoff('order number not recognised')}return say('I could not read an order number. It looks like SO-013303. Please try again.')}
  if(!r.o){S.tries=(S.tries||0)+1;if(S.tries>=2)return handoff('order not found');return say('I cannot find '+r.id+'. Please check and try again.')}
  S.order=r.id;if(S.topic=='wismo'){say(answerStatus(r.o,r.id)+' Did that answer your question?');S.ask='yn';return}
  if(S.topic=='stockout'){say(answerStatus(r.o,r.id));return handoff('stock problem on '+r.id)}
  if(S.topic=='return'){S.ask='reason';say('What is the reason for the return? (faulty, wrong item, changed mind, late delivery, other)');return}
  if(S.topic=='wrongitem'){S.ask='desc';say('Please describe what is wrong.');return}}
 if(S&&S.ask=='yn'){if(/^(yes|yep|yeah|y|thanks|thank)/i.test(u)){say('Glad to help. Goodbye. [placeholder]');return end('resolved')}return handoff('status did not answer the question')}
 if(S&&S.ask=='reason'){S.reason=u;return handoff('return of '+S.order+', reason '+u)}
 if(S&&S.ask=='desc'){return handoff('problem with '+S.order+': '+u)}
 const t=route(u);
 if(t=='fallback'){miss++;if(miss>=2)return handoff('not understood twice');return say('Sorry, I did not get that. I can help with orders, stock problems and returns, or you can ask for a person.')}
 miss=0;if(t=='greeting')return say('Hello! What can I help with?');if(t=='goodbye'){say('Goodbye.');return end('resolved','goodbye')}if(t=='agent')return handoff('customer asked');
 S={topic:t,ask:'order'};say('Sure. What is your order number? (like SO-013303)')}
document.getElementById('f').onsubmit=e=>{e.preventDefault();const i=document.getElementById('t'),u=i.value.trim();if(!u)return;i.value='';say(u,'u');handle(u)};
log.addEventListener('click',e=>{if(e.target.classList.contains('chip')){say(e.target.dataset.s,'u');handle(e.target.dataset.s)}});
window.newSession=()=>{if(S)end('abandoned');start()};window.sendText=u=>{say(u,'u');handle(u)};
</script></body></html>'''
tp={k:dict(name=v['name'],phrases=v['phrases']) for k,v in chat9.TOPICS.items()}
tp1={k:dict(name=v['name'],phrases=v['phrases']) for k,v in chat9.TOPICS_V1.items()}
open(f'{ROOT9}/R360_P09_ChatbotPrototype_v1.0.html','w').write(html.replace('__TOPICS1__',json.dumps(tp1)).replace('__TOPICS__',json.dumps(tp)).replace('__ORDERS__',json.dumps(ORD)))
print(ORD)
