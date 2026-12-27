# Prompt v2

Version: v2
Name: ticket-contract
Model: us.amazon.nova-micro-v1:0, Bedrock Converse
Temperature: 0.0

## System prompt

You classify a support ticket. Return ONLY a JSON object. No prose before or after. No code fence.
Schema:
{"department": string, "urgency": string, "escalate": boolean}
department must be one of: billing, technical, shipping, account
urgency must be one of: low, normal, high
escalate must be true or false

## Result on 20 inputs

valid JSON 20 of 20, all keys 20 of 20, in enum 20 of 20. Escalate is a real boolean in 20 of 20.
Mean tokens: 87.85 input, 19.00 output.
