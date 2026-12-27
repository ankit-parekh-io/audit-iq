from context import *
POLICY={'limit':500,'currency':'USD','version':'P17','review_category':'Equipment'}
def requests():
    return [dict(id='R'+str(101+i),item=item,amount=cost,quote=quote) for i,(item,cost,quote) in enumerate([
        ('Supplies',120,True),('Equipment',380,True),('Printing',720,True),
        ('Supplies',430,False),('Printing',200,True),('Equipment',950,True),
        ('Printing',500,True),('Supplies',501,True),('Equipment',240,False),
        ('Printing',210,True),('Supplies',80,True),('Equipment',410,True)])]
def route(req,policy):
    if not req['quote']:return 'Return','The request is missing a quote.'
    if req['amount']>policy['limit']:return 'Review',f"The amount exceeds the USD {policy['limit']} limit."
    if req['item']==policy['review_category']:return 'Review','Equipment needs a second reviewer regardless of price.'
    return 'Approve','The quote is present, the amount is within the limit and the category is eligible.'
def decide(s,r):
    start=len(s.log)
    key=r['id']
    policy=s.get('Intake','policy','procurement-P17')
    checkpoint=dict(request=r,policy=policy)
    s.put('Intake','queue',key+'-ready',checkpoint)
    fault=key=='R108'
    if fault:s.record('Router','simulated interruption','queue',key,time.perf_counter())
    # The routing stage receives only a checkpoint key.
    result=resume(s,key)
    return dict(**result,events=[x['id'] for x in s.log[start:]],resumed=fault)
def resume(s,key):
    checkpoint=s.get('Router','queue',key+'-ready')
    req,rule=checkpoint['request'],checkpoint['policy']
    if req['id']!=key or rule!=POLICY:raise ValueError('Invalid checkpoint')
    action,why=route(req,rule)
    out=dict(request=req,rule=rule['version'],action=action,why=why)
    s.put('Router','decisions',key+'-final',out)
    stored=s.get('Auditor','decisions',key+'-final')
    if stored!=out:raise ValueError('Readback mismatch')
    return stored
def run(s):
    s.put('Policy owner','policy','procurement-P17',POLICY)
    cases=[decide(s,r) for r in requests()]
    assert all(route(c['request'],POLICY)==(c['action'],c['why']) for c in cases)
    return dict(cases=cases,policy=POLICY)
if __name__=='__main__':execute('AuditIQ',run)
