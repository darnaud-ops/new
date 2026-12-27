# Module 2 Lab 1: Frame a Business Problem as a Machine Learning Problem

Name: Daz Arnaud

Organization: Santa Monica College tutoring centers

GitHub portfolio repository URL: https://github.com/darnaud-ops/new/tree/claude/claude-md-docs-0a6ucv/CS79F

Date started: November 4, 2026

## Step 1: Business request

Santa Monica College offers tutoring appointments through its tutoring centers. I propose identifying appointments at risk of a no-show so staff can send one extra reminder. This is a proposed use case, not a claim that SMC currently runs this model.

Source: https://www.smc.edu/student-support/academic-support/tutoring-centers/

## Prediction 1: Threshold

I predicted a threshold near 0.05 before calculating. My reason was, "A missed tutoring session costs more than an extra reminder."

## Step 2: Machine learning problem

Type: Binary classification.

Input: One scheduled tutoring appointment, evaluated 24 hours before the session.

Features: Lead time between booking and session, day of week, session time, delivery mode, subject area, prior no-show count, prior attendance count, and confirmation status at the time of prediction.

Output: Probability that the student will miss the appointment without advance cancellation.

Decision: If the probability exceeds the cost-based threshold, send one extra reminder. Do not cancel an appointment or deny tutoring access based on this score.

## Step 3: Threshold from money

Cost of an unnecessary reminder, false positive: Estimated $0.50 in service and staff time.

Cost of a missed session, false negative: Estimated $25 in scheduled tutor time that another student might have used.

These are planning estimates. They are not SMC accounting figures.

Act when p x $25 > $0.50. The threshold is p > $0.50 / $25 = 0.02.

My predicted 0.05 is higher than the computed 0.02. Both are far below 0.5.

## Step 4: Metric

I would optimize recall for genuine no-shows. A missed session costs an estimated 50 times as much as an extra reminder, so false negatives drive the decision. I would also monitor the number of extra reminders to avoid wasting staff time.

## Step 5: Data and weakest point

I would need one to two academic years of appointment records from SMC's scheduling system. The records must include booking timestamps, reminder history, cancellation timestamps, and actual attendance status.

The weakest point is how staff record attendance across tutoring centers. A student who cancels in advance must not be labeled as a no-show.

## Prediction 2: Deciding property

I predicted consistency. My reason was, "Consistency, because identical appointment details should get the same decision."

## Step 6: Foundation model

I would start with a tabular classifier instead of a foundation model. Structured appointment fields and a single probability output favor a repeatable classifier. Consistency was the deciding property I predicted, and it remains the deciding property after the comparison. I would test a foundation model only if unstructured notes or messages became essential inputs, after a privacy review.
