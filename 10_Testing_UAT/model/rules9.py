"""The Phase 06/08 rules as plain functions. Used to run the flow test cases and to check the JSON definitions."""
def tier(v,lo=8000,hi=25000): return 'Procurement Manager' if v<lo else ('COO' if v<=hi else 'CFO')
def refund_guard(check_done,refund,order_value,limit=250,partial_reason=True):
    if not check_done: return 'Blocked'
    if refund>order_value+0.005: return 'Blocked'
    if refund<order_value and not partial_reason: return 'Blocked'
    return 'NeedsSupervisor' if refund>limit else 'Allowed'
def count_flag(system,counted):
    return abs(counted-system)>max(0.05*system,3)
def close_guard(n_notifications): return 'Allowed' if n_notifications>0 else 'Blocked'
def apply_movement(on_hand,qty): return ('Applied',on_hand+qty) if on_hand+qty>=0 else ('Refused',on_hand)
def approval_clock(hours,t):
    lim={'Procurement Manager':8,'COO':24,'CFO':48}[t]
    return 'Escalate' if hours>lim else ('Remind' if hours>=lim/2 else 'None')
TESTS=[
 ('T-F02-1',lambda:apply_movement(5,-2),('Applied',3)),('T-F02-2',lambda:apply_movement(1,-2),('Refused',1)),
 ('T-F06-1',lambda:close_guard(0),'Blocked'),('T-F06-2',lambda:close_guard(1),'Allowed'),
 ('T-F07-1',lambda:tier(7999.99),'Procurement Manager'),('T-F07-2',lambda:tier(8000),'COO'),('T-F07-3',lambda:tier(25000.01),'CFO'),
 ('T-F08-1',lambda:approval_clock(4.5,'Procurement Manager'),'Remind'),('T-F08-2',lambda:approval_clock(25,'COO'),'Escalate'),
 ('T-F10-1',lambda:refund_guard(False,50,100),'Blocked'),('T-F10-2',lambda:refund_guard(True,251,400),'NeedsSupervisor'),('T-F10-3',lambda:refund_guard(True,120,100),'Blocked'),
 ('T-F13-1',lambda:count_flag(100,94),True),('T-F13-2',lambda:count_flag(10,12),False),
]
def run():
    out=[]
    for i,f,e in TESTS:
        g=f();out.append((i,g,e,'Pass' if g==e else 'FAIL'))
    return out
if __name__=='__main__':
    for r in run():print(r)
