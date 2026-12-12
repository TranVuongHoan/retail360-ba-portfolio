from p7data import SPR7,US
usd={u[0]:u for u in US}
def sp(*ids):return ', '.join(f'S{SPR7[i]}' for i in ids if i in SPR7)
# flow id, name, trigger, story ids, purpose, notes
FLOWS=[
('F-01','Hourly stock load','Schedule, hourly','US-07','Read the POS export, update stock levels from sales (writes movements of type SALE); fall back to twice daily (CR-04)','Depends on T07 spike; run time under 10 minutes (NFR-03)'),
('F-02','Apply stock movement','When a movement row is created','US-04, US-03, US-06','Update stock_level on hand and reserved; refuse a result below zero (VR-11)','Run one at a time per site (concurrency control) to avoid lost updates (RSK-33)'),
('F-03','Order feed import','Schedule, every 15 minutes','US-09','Create or update customer_order and order_line from the web and POS feed (INT-08); no customer details copied (RULE-18)','Feed format unconfirmed (ISS-10)'),
('F-04','Release order','When supervisor presses Release in the app','US-10','Check available stock for each line (RULE-01), reserve it, set RELEASED, write audit','Weekend release by on-duty supervisor (RULE-02)'),
('F-05','Customer notice for exception','When an exception row is created or its resolution is chosen','US-19','Send one notice by the chosen channel within 15 minutes (NFR-16); create a call task if no contact method; write notification row','Provider not chosen (ISS-15)'),
('F-06','Exception close guard','Before an exception is resolved','US-20','Block resolve until a notification row exists (RULE-04)','Also a Dataverse business rule where possible'),
('F-07','Approval routing','When a purchase request is submitted','US-23','Choose the tier from value (RULE-05) and create the approval row with a due time','Tier limits read from setting table (NFR-13)'),
('F-08','Approval clock and reminder','Schedule, every 30 minutes in working hours','US-25','Send a reminder at half the limit; at expiry reassign to the named delegate (RULE-06)','Working-hours calendar unconfirmed (ISS-08)'),
('F-09','Requester status notice','When a request status changes','US-26','Email the requester','Should, sprint 5'),
('F-10','Return check and refund guard','Before a refund row is created','US-28, US-29, US-31','Refuse refund until standard_check_done (RULE-08); refund above agent limit goes to the supervisor (RULE-10); refund not above order value (RULE-09)','Refund limit AUD 250 is proposed (ISS-09)'),
('F-11','Return step stamps','When a return changes status','US-32','Write a return_step row per step','Should'),
('F-12','Audit writer','When stock movement, refund or approval rows change','US-36','Append an audit_log row with user, time, before and after (RULE-15); no customer names in the entry (NFR-07)','Volume drives capacity (ISS-17)'),
('F-13','Count variance flag','When a count is saved','US-05, US-03','Compare counted and system quantity; flag above 5% or 3 units, whichever larger (RULE-12) and notify the Warehouse Manager','Should for the notice, Must for the variance'),
('F-14','Weekly indicators','Schedule, Monday 05:00','US-33, US-46','Calculate count accuracy, release within 4 h, return check rate, approval time, where-is-my-order contacts and weekly active users into weekly_indicator','Contacts count needs the service tool export (ISS-18)'),
('F-15','Finance export','Schedule, nightly','US-34','Write a CSV of refunds and approvals to the finance drop (INT-11)','Should'),
('F-16','User and role sync','When an Entra group changes','US-35','Assign the matching security role; remove it when a person leaves (INT-13)','Joiner, mover, leaver'),
('F-17','Weekly count plan','Schedule, Friday 14:00','US-08','Propose next week\'s count list per site by ABC class and last count date, outside peak trading (RULE-13)','Could, sprint 10'),
]
def flow_rows():
    out=[]
    for f in FLOWS:
        ids=[x.strip() for x in f[3].split(',')]
        ss=sorted({SPR7[i] for i in ids if i in SPR7})
        out.append((f[0],f[1],f[2],f[3],'S'+'/'.join(map(str,ss)) if ss else '—',f[4],f[5]))
    return out
