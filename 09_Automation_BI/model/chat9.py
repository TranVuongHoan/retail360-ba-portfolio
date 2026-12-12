"""Chatbot design data (OPT-03, deferred by CR-02). Phrases and test utterances are written by the BA; they are not customer words."""
TOPICS={
'wismo':dict(name='Where is my order',phrases=['where is my order','track my order','order status','has my order shipped','when will my parcel arrive','my delivery is late','check my delivery'],entities=['OrderNumber'],action='Order status lookup (web platform feed, INT-08)'),
'stockout':dict(name='Stock unavailable after payment',phrases=['my order was cancelled because no stock','item out of stock after i paid','you cancelled my order','stock unavailable after payment','order cancelled no stock','refund for out of stock item'],entities=['OrderNumber'],action='Order status lookup; then hand over'),
'return':dict(name='Return or refund',phrases=['i want to return an item','how do i return','start a return','send it back for a refund','i need a refund','return my order'],entities=['OrderNumber','ReturnReason'],action='Collect details; hand over (return flow F-10 sits behind the agent)'),
'wrongitem':dict(name='Wrong or missing item',phrases=['i got the wrong item','item missing from my order','wrong product delivered','my parcel arrived damaged','part of my order is missing','received something different'],entities=['OrderNumber'],action='Collect details; hand over'),
'agent':dict(name='Talk to a person',phrases=['talk to a person','speak to an agent','human please','i want to speak to someone','connect me to customer service','real person'],entities=[],action='Transfer to agent with context (system topic Escalate)'),
'greeting':dict(name='Greeting',phrases=['hi','hello','hey there','good morning','good afternoon'],entities=[],action='Show the menu'),
'goodbye':dict(name='Goodbye',phrases=['bye','goodbye','thanks that is all','no thanks','that is all'],entities=[],action='End the conversation'),
}
import copy
TOPICS_V1=copy.deepcopy(TOPICS)
TESTS=[ # (utterance, expected topic or 'fallback')  -- written before the first run and not changed after
('where is my parcel','wismo'),('can you track my order please','wismo'),('what is the status of my order','wismo'),('has my order been sent yet','wismo'),('when does my delivery arrive','wismo'),('my order is late where is it','wismo'),('i want to check my delivery','wismo'),('order tracking','wismo'),
('you cancelled my order because the item was out of stock','stockout'),('why was my order cancelled no stock','stockout'),('the product was not available after i paid','stockout'),('i paid but the item is out of stock','stockout'),('refund because item was unavailable','stockout'),('order cancelled after payment','stockout'),('stock was not available for my order','stockout'),('my order was cancelled','stockout'),
('i would like to return something','return'),('how can i return this','return'),('i want my money back','return'),('start a refund','return'),('can i send this back','return'),('return an item i bought','return'),('i need to make a return','return'),('refund request','return'),
('the wrong item arrived','wrongitem'),('something is missing from my parcel','wrongitem'),('i received the wrong product','wrongitem'),('my item arrived broken','wrongitem'),('one of my items is missing','wrongitem'),('they sent me something different','wrongitem'),('delivered damaged','wrongitem'),('missing item in my order','wrongitem'),
('i want to talk to a human','agent'),('let me speak to someone','agent'),('can i speak to an agent','agent'),('customer service please','agent'),('get me a real person','agent'),('i need to talk to a person','agent'),('connect me with a human','agent'),('agent','agent'),
('hello','greeting'),('hi there','greeting'),('good morning','greeting'),('hey','greeting'),
('goodbye','goodbye'),('thanks bye','goodbye'),('no thanks that is all','goodbye'),('bye for now','goodbye'),
('do you sell gift cards','fallback'),('what is the weather today','fallback'),('i want to complain about a staff member','fallback'),('i need a tax invoice','fallback'),('what are your opening hours','fallback'),('do you price match','fallback'),('how do i change my password','fallback'),('is the warranty valid for two years','fallback'),
]

# v2: phrases added after the error analysis of TESTS (so TESTS is no longer a held-out set for v2)
ADD={'wismo':['where is my parcel','when does my delivery arrive','parcel tracking'],'stockout':['the product was not available','item was unavailable','stock was not available','refund because it was unavailable'],
 'return':['i would like to return something','i want my money back','start a refund','make a return','refund request'],'wrongitem':['something is missing from my parcel','item arrived broken','one of my items is missing','delivered damaged','arrived broken'],
 'agent':['agent','operator'],'greeting':['hey']}
for k,v in ADD.items(): TOPICS[k]['phrases']=TOPICS[k]['phrases']+v
# a NEW held-out set, written after v2 phrases were fixed
TESTS2=[('where can i find my parcel','wismo'),('track delivery','wismo'),('is my order on the way','wismo'),('when will it be delivered','wismo'),
('the item i ordered was not in stock so you cancelled it','stockout'),('cancelled order because unavailable','stockout'),('i paid and then it was cancelled for no stock','stockout'),('item not in stock refund','stockout'),
('i would like a refund please','return'),('return a product','return'),('how to send back an item','return'),('i want to return my order','return'),
('my parcel arrived with the wrong item','wrongitem'),('product was broken when it arrived','wrongitem'),('there is an item missing in the box','wrongitem'),('they delivered the wrong thing','wrongitem'),
('give me a person to talk to','agent'),('is there a human i can talk to','agent'),('hello there','greeting'),('good evening','greeting'),('thanks goodbye','goodbye'),('that is all thanks','goodbye'),
('can i pay with afterpay','fallback'),('where is the nearest store','fallback'),('do you offer student discounts','fallback'),('my account is locked','fallback'),('i need help with my warranty claim','fallback'),('what time does the store close','fallback')]
