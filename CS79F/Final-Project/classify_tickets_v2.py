import boto3, json
REGION="us-west-2"
MODEL="us.amazon.nova-micro-v1:0"
ROWS=[
 ("B1","I was charged twice for my subscription this month and need one refunded.","billing"),
 ("B2","My invoice shows a charge I do not recognize from the 14th.","billing"),
 ("B3","Why was I billed 49 dollars when my plan is supposed to be 39 dollars?","billing"),
 ("B4","You charged my card again after I already canceled last month.","billing"),
 ("T1","The app crashes every time I open the reports tab on my phone.","technical"),
 ("T2","The export to CSV button does nothing when I click it.","technical"),
 ("T3","Video calls keep dropping after about thirty seconds.","technical"),
 ("T4","The dashboard loads a blank white screen in both Chrome and Firefox.","technical"),
 ("A1","I need to change the email address on my account.","account"),
 ("A2","I want to update the phone number on my profile.","account"),
 ("A3","How do I add a second user to my team account?","account"),
 ("A4","I forgot which email I signed up with and cannot find my account.","account"),
 ("O1","What is the capital of France?","unclear"),
]
SYS=("You are a support ticket router. Classify the customer message into exactly one category and "
     "reply with only that one lowercase word. Categories: "
     "billing (charges, refunds, invoices, payments, or being charged after canceling); "
     "technical (bugs, crashes, errors, buttons or features not working, or performance problems); "
     "account (profile details, changing an email or phone number, login, adding users, or finding an account). "
     "If the message is not a support request at all, reply with exactly: unclear. "
     "Reply with only the one word and nothing else.")
QUEUES={"billing","technical","account"}
def route(label):
    # anything outside the three queues, including unclear, goes to a person
    # the human review queue itself is not built, this only names the destination
    return label if label in QUEUES else "human_review"
brt=boto3.client("bedrock-runtime", region_name=REGION)
results=[]; correct=0; tin=0; tout=0
for rid,msg,true in ROWS:
    r=brt.converse(modelId=MODEL, system=[{"text":SYS}],
        messages=[{"role":"user","content":[{"text":"Message: "+msg}]}],
        inferenceConfig={"maxTokens":5,"temperature":0})
    out=r["output"]["message"]["content"][0]["text"].strip().lower().strip(".")
    u=r["usage"]; ok=(out==true); correct+=ok; tin+=u["inputTokens"]; tout+=u["outputTokens"]
    print("%-3s true=%-9s pred=%-10s route=%-12s %s  in=%d out=%d"%(rid,true,out,route(out),"OK" if ok else "X",u["inputTokens"],u["outputTokens"]))
    results.append({"id":rid,"msg":msg,"true":true,"pred":out,"route":route(out),"ok":bool(ok),"in":u["inputTokens"],"out":u["outputTokens"]})
acc=correct/len(ROWS)
print("-"*54)
print("ACCURACY %d/%d = %.4f"%(correct,len(ROWS),acc))
print("TOKENS total in=%d out=%d"%(tin,tout))
json.dump({"model":MODEL,"region":REGION,"prompt":"v2_with_definitions","accuracy":acc,"correct":correct,"n":len(ROWS),"total_in":tin,"total_out":tout,"results":results},
          open("/tmp/fp_results2.json","w"), indent=2)
print("WROTE /tmp/fp_results2.json")
