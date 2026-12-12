"""Single source of truth for the Phase 04 data model (entities, attributes, relationships)."""
# attribute tuple: name, type, nullable('N' not null / 'Y' null), key ('PK','FK:table','UQ',''), description, source, pii('P'/''), rules
E=[]
def ent(i,t,name,desc,attrs,owner):E.append(dict(id=i,t=t,name=name,desc=desc,attrs=attrs,owner=owner))
ent('ENT-01','customer','Customer','A person who buys or contacts; guest checkout allowed (customer_id on orders may be null)',[
('customer_id','int','N','PK','Surrogate key','new','',''),
('full_name','str(120)','N','','Customer name','web platform','P',''),
('email','str(160)','Y','UQ','Contact email','web platform','P','VR-17'),
('phone','str(30)','Y','','Contact phone','web platform','P',''),
('marketing_consent','bool','N','','Consent to marketing','new','P',''),
('created_at','ts','N','','Record created','new','','')],'ST-11')
ent('ENT-02','product','Product','A stock keeping unit sold or bought',[
('sku','str(20)','N','PK','Stock keeping unit code','POS, stock sheet','',''),
('product_name','str(160)','N','','Product name','POS','',''),
('category','str(40)','N','','Main category (Electronics, Home and Lifestyle, Accessories)','POS','','VR-05'),
('abc_class','str(1)','N','','Sales-velocity class A, B or C','stock counts','',''),
('unit_cost','dec(10,2)','Y','','Landed unit cost','accounting export','',''),
('is_active','bool','N','','Currently sold','POS','','')],'ST-09')
ent('ENT-03','location','Location','A store, warehouse or the online channel that holds or sells stock',[
('location_id','str(10)','N','PK','STR-01..12, WH-01, WH-02, ONLINE','orders','',''),
('location_type','str(10)','N','','STORE, WAREHOUSE or ONLINE','stock counts','','VR-02'),
('location_name','str(80)','N','','Name','stakeholder register','',''),
('state','str(3)','N','','State code','orders','','VR-03'),
('is_active','bool','N','','Operating','new','','')],'ST-08')
ent('ENT-04','stock_level','StockLevel','Current quantity of one product at one location',[
('location_id','str(10)','N','PK,FK:location','Location','new','',''),
('sku','str(20)','N','PK,FK:product','Product','new','',''),
('on_hand_qty','int','N','','Physical units believed present','stock sheet','','VR-11'),
('reserved_qty','int','N','','Units reserved by paid orders','new','','VR-11'),
('updated_at','ts','N','','Last change','new','',''),
('source','str(12)','N','','POS_FEED, SCAN, COUNT or MANUAL','new','','')],'ST-08')
ent('ENT-05','stock_movement','StockMovement','Every change to stock: sale, receipt, transfer, adjustment, return',[
('movement_id','int','N','PK','Surrogate key','new','',''),
('location_id','str(10)','N','FK:location','Where','new','',''),
('sku','str(20)','N','FK:product','What','new','',''),
('movement_type','str(12)','N','','SALE, RECEIPT, TRANSFER_OUT, TRANSFER_IN, ADJUSTMENT, RETURN','new','','VR-13'),
('qty','int','N','','Signed quantity','new','','VR-13'),
('occurred_at','ts','N','','When it happened','new','',''),
('ref_type','str(12)','Y','','ORDER, TRANSFER, RETURN, COUNT','new','',''),
('ref_id','str(20)','Y','','Reference identifier','new','',''),
('recorded_by','int','Y','FK:app_user','Who recorded it (null for feeds)','new','','')],'ST-08')
ent('ENT-06','stock_count','StockCount','A physical count compared with the system quantity',[
('count_id','str(12)','N','PK','SC-nnnnn','stock counts','',''),
('count_date','date','N','','Date counted','stock counts','',''),
('location_id','str(10)','N','FK:location','Where','stock counts','',''),
('sku','str(20)','N','FK:product','What','stock counts','',''),
('system_qty','int','N','','Quantity system showed','stock counts','',''),
('counted_qty','int','N','','Quantity found','stock counts','','VR-12'),
('counted_by','int','Y','FK:app_user','Counter','new','','')],'ST-08')
ent('ENT-07','customer_order','CustomerOrder','A customer purchase in any channel',[
('order_id','str(12)','N','PK','SO-nnnnnn','orders','','VR-01'),
('customer_id','int','Y','FK:customer','Null for guest checkout','new','',''),
('channel','str(24)','N','','Online home delivery, Store-assisted, Click and collect','orders','','VR-02'),
('store_id','str(10)','Y','FK:location','Store for store-assisted and click and collect','orders','',''),
('delivery_state','str(5)','N','','Delivery state (SA, VIC, NSW, Other)','orders','','VR-03'),
('fulfil_location_id','str(10)','N','FK:location','Fulfilling site','orders','',''),
('order_ts','ts','N','','Order placed','orders','',''),
('payment_ts','ts','Y','','Payment confirmed','orders','',''),
('release_ts','ts','Y','','Released to pick','orders','',''),
('dispatch_ts','ts','Y','','Dispatched','orders','','VR-06'),
('promised_date','date','N','','Promised delivery date','orders','','VR-21'),
('delivered_ts','ts','Y','','Delivered','orders','','VR-07'),
('order_status','str(12)','N','','PLACED, PAID, RELEASED, PICKED, DISPATCHED, READY (click and collect), DELIVERED, CANCELLED','new','','VR-07'),
('order_value','dec(10,2)','N','','Total value AUD','orders','','VR-04'),
('category_main','str(24)','N','','Main category of the basket','orders','','VR-05'),
('promo_week','bool','N','','In a promotion week','orders','',''),
('error_flag','bool','N','','Wrong or missing item reported or found','orders','','')],'ST-05')
ent('ENT-08','order_line','OrderLine','One product on an order',[
('order_id','str(12)','N','PK,FK:customer_order','Order','new','',''),
('line_no','int','N','PK','Line number','new','',''),
('sku','str(20)','N','FK:product','Product','new','',''),
('qty','int','N','','Quantity ordered','new','','VR-19'),
('unit_price','dec(10,2)','N','','Price per unit','new','','VR-04'),
('stock_issue','bool','N','','Item not found at pick','orders (order level)','','')],'ST-05')
ent('ENT-09','carrier','Carrier','A delivery carrier',[
('carrier_id','str(10)','N','PK','Carrier A, B, C','orders','',''),
('carrier_name','str(80)','N','','Name','new','',''),
('is_active','bool','N','','Under contract','new','','')],'ST-08')
ent('ENT-10','shipment','Shipment','A parcel leaving a site for a customer',[
('shipment_id','int','N','PK','Surrogate key','new','',''),
('order_id','str(12)','N','FK:customer_order','Order','new','',''),
('carrier_id','str(10)','N','FK:carrier','Carrier','orders','',''),
('tracking_no','str(40)','Y','','Carrier tracking number','carrier portal','',''),
('dispatched_at','ts','Y','','Left the site','orders','','VR-06'),
('delivered_at','ts','Y','','Delivered','orders','','VR-07')],'ST-08')
ent('ENT-11','stock_transfer','StockTransfer','Movement of stock between two locations',[
('transfer_id','int','N','PK','Surrogate key','new (email today)','',''),
('from_location_id','str(10)','N','FK:location','Sending location','new','','VR-20'),
('to_location_id','str(10)','N','FK:location','Receiving location','new','','VR-20'),
('sku','str(20)','N','FK:product','Product','new','',''),
('qty','int','N','','Quantity','new','','VR-13'),
('order_id','str(12)','Y','FK:customer_order','Order that triggered it','new','',''),
('transfer_status','str(12)','N','','REQUESTED, SHIPPED, RECEIVED, CANCELLED','new','',''),
('requested_at','ts','N','','Requested','new','',''),
('received_at','ts','Y','','Received','new','','')],'ST-08')
ent('ENT-12','exception_record','ExceptionRecord','A visible problem on an order (replaces the handwritten slip)',[
('exception_id','int','N','PK','Surrogate key','new','',''),
('order_id','str(12)','N','FK:customer_order','Order','new','',''),
('exception_type','str(24)','N','','STOCK_SHORT, DAMAGED, WRONG_ITEM, LATE, OTHER','new','',''),
('raised_by','int','N','FK:app_user','Who raised it','new','',''),
('raised_at','ts','N','','Raised','new','',''),
('resolved_at','ts','Y','','Resolved','new','',''),
('note','str(400)','Y','','Free text','new','','')],'ST-05')
ent('ENT-13','return_request','ReturnRequest','A customer request to return an item',[
('return_id','str(12)','N','PK','RT-nnnnnn','returns','','VR-09'),
('order_id','str(12)','N','FK:customer_order','Original order','returns','',''),
('request_ts','ts','N','','Requested','returns','',''),
('channel','str(24)','N','','Channel of the order','returns','','VR-02'),
('handled_by_unit','str(20)','N','','Store, Customer Service or Warehouse','returns','',''),
('reason','str(30)','N','','Reason code','returns','',''),
('return_status','str(12)','N','','REQUESTED, CHECKED, DECIDED, REFUNDED, REJECTED, CLOSED','new','',''),
('standard_check_done','bool','N','','Standard check completed','returns','','VR-14'),
('decision_ts','ts','Y','','Decision made','returns','','VR-08'),
('decided_by','int','Y','FK:app_user','Decision maker','new','','')],'ST-10')
ent('ENT-14','refund','Refund','Money returned for a return',[
('refund_id','int','N','PK','Surrogate key','new','',''),
('return_id','str(12)','N','FK:return_request','Return','returns','',''),
('refund_amount','dec(10,2)','N','','Amount AUD','returns','','VR-10'),
('issued_at','ts','N','','Issued','returns','',''),
('without_valid_return','bool','N','','Refunded without the item or valid claim (leakage flag)','returns','','')],'ST-10')
ent('ENT-15','supplier','Supplier','A supplier of stock',[
('supplier_id','int','N','PK','Surrogate key','new','',''),
('supplier_name','str(120)','N','','Name','accounting export','',''),
('order_email','str(160)','Y','','Where purchase orders are sent','new','P',''),
('is_active','bool','N','','Current','new','','')],'ST-09')
ent('ENT-16','purchase_request','PurchaseRequest','A request to buy stock',[
('request_id','str(12)','N','PK','PR-nnnn','purchase requests','',''),
('supplier_id','int','Y','FK:supplier','Supplier','new','',''),
('requested_by','int','N','FK:app_user','Requester','purchase requests','',''),
('request_ts','ts','N','','Requested','purchase requests','',''),
('value_aud','dec(12,2)','N','','Value AUD','purchase requests','','VR-15'),
('request_status','str(12)','N','','REQUESTED, APPROVED, REJECTED, ORDERED','new','',''),
('is_urgent','bool','N','','Urgent need','new','',''),
('expedited_freight','bool','N','','Express freight booked','purchase requests','','VR-16'),
('expedite_reason_code','str(20)','Y','','Reason for expediting','new','','VR-16')],'ST-09')
ent('ENT-17','approval','Approval','A decision step on a purchase request',[
('approval_id','int','N','PK','Surrogate key','new','',''),
('request_id','str(12)','N','FK:purchase_request','Request','new','',''),
('approver_id','int','N','FK:app_user','Approver','purchase requests','',''),
('tier','str(12)','N','','PROCUREMENT, COO or CFO','purchase requests','','VR-15'),
('due_ts','ts','N','','Decision due (8 h or 24 h clock)','new','',''),
('decided_ts','ts','Y','','Decision made','purchase requests','','VR-15'),
('decision','str(10)','Y','','APPROVED or REJECTED','new','','')],'ST-09')
ent('ENT-18','customer_contact','CustomerContact','A customer enquiry',[
('contact_id','str(12)','N','PK','CT-nnnnnn','service contacts','',''),
('customer_id','int','Y','FK:customer','Customer','new','',''),
('order_id','str(12)','Y','FK:customer_order','Linked order','service contacts','',''),
('channel','str(12)','N','','Email, Phone, Web chat','service contacts','',''),
('reason','str(40)','N','','Contact reason','service contacts','',''),
('contact_ts','ts','N','','Received','service contacts','',''),
('first_response_ts','ts','Y','','First response','service contacts','','VR-22'),
('resolved_ts','ts','Y','','Resolved','service contacts','',''),
('csat_score','int','Y','','1 to 5 where answered','service contacts','','VR-18'),
('handled_by','int','Y','FK:app_user','Agent','new','','')],'ST-10')
ent('ENT-19','app_user','AppUser','A person or service account using the system',[
('user_id','int','N','PK','Surrogate key','new','',''),
('user_name','str(120)','N','','Name','new','P',''),
('role_id','str(8)','N','FK:role','Role','new','',''),
('location_id','str(10)','Y','FK:location','Home location','new','',''),
('is_active','bool','N','','Account active','new','','')],'ST-12')
ent('ENT-20','role','Role','A user role (from D02.14)',[
('role_id','str(8)','N','PK','ROL-01 to ROL-12','D02.14','',''),
('role_name','str(60)','N','','Role name','D02.14','',''),
('can_approve_refund','bool','N','','May decide refunds','new','',''),
('refund_limit_aud','dec(10,2)','Y','','Written limit (to be set, DEC-07)','new','','')],'ST-12')
ent('ENT-21','notification','Notification','A message sent to a customer',[
('notification_id','int','N','PK','Surrogate key','new','',''),
('order_id','str(12)','N','FK:customer_order','Order','new','',''),
('notification_type','str(16)','N','','CONFIRMED, SHORTFALL, DISPATCHED, DELAYED','new','',''),
('sent_at','ts','N','','Sent','new','','')],'ST-05')
ent('ENT-22','audit_log','AuditLog','Who changed what and when (M-07)',[
('audit_id','int','N','PK','Surrogate key','new','',''),
('user_id','int','Y','FK:app_user','Who (null for system)','new','',''),
('action','str(12)','N','','CREATE, UPDATE, DELETE, APPROVE','new','',''),
('entity_name','str(40)','N','','Table changed','new','',''),
('entity_key','str(40)','N','','Key of the row','new','',''),
('occurred_at','ts','N','','When','new','',''),
('detail','str(400)','Y','','Before and after summary','new','','')],'ST-16')
def sqltype(t):
    if t=='int':return 'INTEGER'
    if t=='bool':return 'INTEGER'
    if t=='ts':return 'TIMESTAMP'
    if t=='date':return 'DATE'
    if t.startswith('str'):return 'VARCHAR'+t[3:]
    if t.startswith('dec'):return 'NUMERIC'+t[3:]
    return t
CHECKS={('location','location_type'):"IN ('STORE','WAREHOUSE','ONLINE')",
('customer_order','channel'):"IN ('Online home delivery','Store-assisted','Click and collect')",
('customer_order','delivery_state'):"IN ('SA','VIC','NSW','Other')",
('customer_order','order_status'):"IN ('PLACED','PAID','RELEASED','PICKED','DISPATCHED','READY','DELIVERED','CANCELLED')",
('customer_order','order_value'):"> 0",
('stock_level','on_hand_qty'):">= 0",
('stock_count','counted_qty'):">= 0",
('stock_movement','movement_type'):"IN ('SALE','RECEIPT','TRANSFER_OUT','TRANSFER_IN','ADJUSTMENT','RETURN')",
('order_line','qty'):"> 0",
('return_request','return_status'):"IN ('REQUESTED','CHECKED','DECIDED','REFUNDED','REJECTED','CLOSED')",
('refund','refund_amount'):">= 0",
('purchase_request','value_aud'):"> 0",
('purchase_request','request_status'):"IN ('REQUESTED','APPROVED','REJECTED','ORDERED')",
('approval','tier'):"IN ('PROCUREMENT','COO','CFO')",
('customer_contact','csat_score'):"BETWEEN 1 AND 5",
('customer_contact','channel'):"IN ('Email','Phone','Web chat')",
('stock_transfer','transfer_status'):"IN ('REQUESTED','SHIPPED','RECEIVED','CANCELLED')"}
def ddl():
    out=["-- R360 Phase 04 physical data model (D04.04). Generated by _tools/p4model.py.",
         "-- Types are PostgreSQL-style; the script also runs in SQLite for testing (sql/check_physical_model.py).","PRAGMA foreign_keys = ON;",""]
    for e in E:
        cols=[];pk=[];fks=[];uq=[]
        for a in e['attrs']:
            n,t,nl,k=a[0],a[1],a[2],a[3]
            s=f"  {n} {sqltype(t)}"+(" NOT NULL" if nl=='N' else "")
            if (e['t'],n) in CHECKS:s+=f" CHECK ({n} {CHECKS[(e['t'],n)]})"
            if t=='bool':s+=f" CHECK ({n} IN (0,1))"
            if 'PK' in k:pk.append(n)
            if 'UQ' in k:uq.append(n)
            for p in k.split(','):
                if p.startswith('FK:'):fks.append((n,p[3:]))
            cols.append(s)
        pkn=[a for a in e['attrs'] if 'PK' in a[3]]
        cons=[f"  PRIMARY KEY ({', '.join(pk)})"]
        for u in uq:cons.append(f"  UNIQUE ({u})")
        for n,tab in fks:
            ref=[x for x in E if x['t']==tab][0];rpk=[a[0] for a in ref['attrs'] if 'PK' in a[3]]
            cons.append(f"  FOREIGN KEY ({n}) REFERENCES {tab} ({rpk[0] if tab!='stock_level' else rpk[0]})")
        out.append(f"CREATE TABLE {e['t']} ( -- {e['id']}\n"+",\n".join(cols+cons)+"\n);\n")
    out+=["CREATE INDEX ix_order_ts ON customer_order (order_ts);","CREATE INDEX ix_order_status ON customer_order (order_status, release_ts);",
    "CREATE INDEX ix_order_fulfil ON customer_order (fulfil_location_id, order_status);","CREATE INDEX ix_movement_sku_loc ON stock_movement (sku, location_id, occurred_at);",
    "CREATE INDEX ix_return_order ON return_request (order_id);","CREATE INDEX ix_contact_order ON customer_contact (order_id);",
    "CREATE INDEX ix_approval_open ON approval (decided_ts, due_ts);","CREATE INDEX ix_audit_entity ON audit_log (entity_name, entity_key);",
    "CREATE INDEX ix_exception_open ON exception_record (order_id, resolved_at);",""]
    return "\n".join(out)
REL=[('customer','places','customer_order','1','0..N','customer_id'),('customer_order','contains','order_line','1','1..N','order_id'),
('product','appears_on','order_line','1','0..N','sku'),('location','fulfils','customer_order','1','0..N','fulfil_location_id'),
('customer_order','ships_as','shipment','1','0..N','order_id'),('carrier','carries','shipment','1','0..N','carrier_id'),
('location','holds','stock_level','1','0..N','location_id'),('product','stocked_as','stock_level','1','0..N','sku'),
('location','records','stock_movement','1','0..N','location_id'),('product','moves_in','stock_movement','1','0..N','sku'),
('location','counts','stock_count','1','0..N','location_id'),('product','counted_in','stock_count','1','0..N','sku'),
('location','sends','stock_transfer','1','0..N','from_location_id'),('location','receives','stock_transfer','1','0..N','to_location_id'),
('customer_order','raises','exception_record','1','0..N','order_id'),('customer_order','leads_to','return_request','1','0..N','order_id'),
('return_request','results_in','refund','1','0..N','return_id'),('supplier','supplies_via','purchase_request','1','0..N','supplier_id'),
('purchase_request','needs','approval','1','1..N','request_id'),('customer','makes','customer_contact','1','0..N','customer_id'),
('customer_order','prompts','customer_contact','1','0..N','order_id'),('customer_order','triggers','notification','1','0..N','order_id'),
('role','grants','app_user','1','0..N','role_id'),('app_user','performs','audit_log','1','0..N','user_id'),
('app_user','requests','purchase_request','1','0..N','requested_by'),('app_user','approves','approval','1','0..N','approver_id'),
('app_user','handles','customer_contact','1','0..N','handled_by'),('app_user','decides','return_request','1','0..N','decided_by')]
def erd():
    s=["erDiagram"]
    card={'1':'||','0..N':'o{','1..N':'|{'}
    for a,v,b,ca,cb,_ in REL:s.append(f"    {a} ||--{card[cb]} {b} : {v}")
    for e in E:
        s.append(f"    {e['t']} {{")
        for a in e['attrs']:
            k='PK' if 'PK' in a[3] else ('FK' if 'FK' in a[3] else ('UK' if 'UQ' in a[3] else ''))
            s.append(f"        {a[1].split('(')[0] if a[1]!='dec(10,2)' else 'decimal'} {a[0]} {k}".rstrip())
        s.append("    }")
    return "\n".join(s)
if __name__=='__main__':
    open('../04_Data_System_Modelling/sql/R360_P04_physical_schema.sql','w').write(ddl())
    open('/tmp/erd.mmd','w').write(erd())
    print(len(E),sum(len(e['attrs']) for e in E),len(REL))
