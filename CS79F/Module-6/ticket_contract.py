# Module 6 Lab 2: validated output contract. Amazon Nova Micro via Bedrock Converse.
# Returns a parsed dict only when the reply is valid JSON, has exactly the schema keys,
# every enum value is allowed, and escalate is a real boolean. Otherwise returns None so the caller can retry.
import boto3, json, time, random
from botocore.exceptions import ClientError

runtime = boto3.client('bedrock-runtime', region_name='us-west-2')
MODEL = 'us.amazon.nova-micro-v1:0'
SCHEMA_KEYS = ['department', 'urgency', 'escalate']
ENUMS = {'department': {'billing','technical','shipping','account'},
         'urgency': {'low','normal','high'}}

SYSTEM = '''You classify a support ticket. Return ONLY a JSON object. No prose before or after. No code fence.
Schema:
{"department": string, "urgency": string, "escalate": boolean}
department must be one of: billing, technical, shipping, account
urgency must be one of: low, normal, high
escalate must be true or false
Example input: My invoice does not match my plan. No rush.
Example output: {"department":"billing","urgency":"low","escalate":false}
Example input: The whole site is down and we go live tomorrow.
Example output: {"department":"technical","urgency":"high","escalate":true}'''

def with_backoff(fn, attempts=6):
    for i in range(attempts):
        try: return fn()
        except ClientError as e:
            if e.response['Error']['Code'] != 'ThrottlingException': raise
            time.sleep((2 ** i) + random.random())
    raise RuntimeError('still throttled')

def call(text, max_tokens=300):
    r = with_backoff(lambda: runtime.converse(modelId=MODEL, system=[{'text': SYSTEM}],
        messages=[{'role':'user','content':[{'text': text}]}],
        inferenceConfig={'maxTokens': max_tokens, 'temperature': 0.0}))
    return r['output']['message']['content'][0]['text'].strip()

def check(raw):
    try:
        obj = json.loads(raw)
    except Exception:
        return None            # not valid JSON
    if set(obj) != set(SCHEMA_KEYS): return None            # wrong keys
    if not all(obj.get(k) in v for k, v in ENUMS.items()): return None   # value outside enum
    if not isinstance(obj.get('escalate'), bool): return None            # wrong type
    return obj

def classify(text, retries=1):
    for _ in range(retries + 1):
        obj = check(call(text))
        if obj is not None: return obj
    return None                 # contract failed after retries, caller decides

if __name__ == '__main__':
    print(classify('Order 30675 shows delivered but nothing arrived.'))
