# Prompt v1

Version: v1
Name: ticket-contract
Model: us.amazon.nova-micro-v1:0, Bedrock Converse
Temperature: 0.0

## System prompt

Read the support ticket and reply with a JSON object giving the department, the urgency, and whether it should be escalated.

## Result on 20 inputs

valid JSON 20 of 20, all keys 20 of 20, in enum 0 of 20. Escalate is a real boolean in 4 of 20.
Mean tokens: 38.85 input, 25.95 output.
