# Support Ticket Router on Amazon Bedrock

A small project for CS 79F. It reads a support message and returns a queue name: billing, technical, or account. Anything else, including unclear, is marked human_review. The queues and the review screen are not built.

## Files
- `FinalProject-Arnaud-submission.pdf` the project document, with the diagram, chart, and six labeled screenshots.
- `FinalProject-notebook.ipynb` the executed notebook, with both prompts run on all 13 messages. Claude wrote the messages and labels.
- `classify_tickets.py` the short prompt.
- `classify_tickets_v2.py` the refined prompt with category definitions and the allowed list check.
- `results.txt` the numbers written by the notebook run.
- `architecture_diagram.png` the diagram.

## How to run
In AWS CloudShell, or any machine with boto3 and AWS credentials that can call Bedrock:

    python3 classify_tickets_v2.py

## Result
Short prompt 10 of 13. Refined prompt 13 of 13. The refined prompt was improved on these same messages, so this is not an estimate for new tickets.

## AWS services used
- Amazon Bedrock (Converse API) with Amazon Nova Micro, billed per call.
- AWS CloudShell to run the code.

## Cleanup
There is no bucket, endpoint, knowledge base, or stack to delete. Files in the CloudShell home directory persist between sessions and can be removed by hand.

Run on December 22, 2026 in AWS CloudShell in the teamdaz AWS account, with Amazon Nova Micro in us-west-2. No SageMaker notebook instance was created.

AI use: Claude wrote and ran the code and drafted the text. The full note is in the submission document.

Portfolio: https://github.com/darnaud-ops/new/tree/claude/claude-md-docs-0a6ucv/CS79F/Final-Project
