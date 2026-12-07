# Pitch speaker script (slides 1–13)

Draft spoken script for the recorded pitch, written with Gemini 4 Neon and fact-checked against the slides and `outputs/`. Adapt it in your own words before recording; every number matches the slides or the verified results in `outputs/` (10.6% vs 6.8% and the 8.6% cut-off are not on the slides). Slides 14–19 are backup for questions and are not presented.

Target: about 1,750 words, roughly 12 to 13 minutes at a normal speaking pace (the limit is 10 to 15 minutes).

**Slide 1 – Opening and proposal (~00:45)**

Good morning, everyone. We're Group 14, and thank you for having us.

You gave us a practical challenge: your reviewers can only check a fraction of incoming loan applications, so how do you point their time at the files that need it most without hiring extra staff?

Using data Asteria already holds, we built a risk-ranking tool that helps your current team find two and a half times as many problem cases as random checks. Over the next twelve minutes, we'll show you how it works for your reviewers, how it performed in testing, what our fairness audit found, and a low-risk way to trial it live.

**Slide 2 – Why random checks miss most problem cases (~00:50)**

Let's start with why random sampling falls short. The FCA's Financial Lives 2024 survey found 24% of UK adults have low financial resilience, so careful affordability checks matter.

In Asteria's past records, 2,180 of 27,000 applications had repayment difficulty. That's 8.07%, or about 1 in 12. We'll call those "problem cases". Under your dataset's definition, a problem case means a late payment early in the loan. It isn't a default, and it says nothing about money lost.

Because those cases are rare, random checks miss most of them. In our test group of 5,400 past applicants, 436 were problem cases. Checking a random 20% finds only about 87 of those 436, so most review time goes on people who had no repayment difficulty.

**Slide 3 – How the risk ranking works (~00:45)**

To point that review time better, we combine three kinds of information Asteria already holds: the application itself, the applicant's history with Asteria, and their accounts with other lenders. Those seven data sources build one profile per applicant.

Our model turns each profile into a single risk score showing how likely repayment difficulty is. Sort incoming applications from highest to lowest, and you have a review queue with the riskiest files first.

Two rules make this test credible. We used only information known on the application day, and we tested the model on 5,400 past applicants that were never used to train it. Here's what that queue looks like on screen.

**Slide 4 – What your reviewers see (~01:00)**

We scored the 3,000 new applications you provided, and every row here is a real applicant from that batch.

The top file has a 60.1% risk of repayment difficulty, alongside its two strongest flags: low external credit scores and 84% of credit elsewhere still owed. Rank two sits at 53.2%, with 67% of past applications refused. Across the 3,000 applications, 600 go to full review, 320 to lighter checks, and 2,080 to standard underwriting.

You may notice row 921: a card over its limit and 73% of past applications refused, yet only an 8.6% risk. Those two reasons are the strongest warning signs for that person, while other parts of the profile pull the overall risk down, which is why your reviewer sees the reasons and not just the score. Let's open one file to see how they use it.

**Slide 5 – Walking through Alex's file (~01:00)**

Meet Alex, an illustrative profile. Alex's numbers are the typical (median) values for the 1,080 applicants in the test review queue, compared with the 4,320 outside it.

Alex ranks in the top 20%, and four clear signs appear on screen. On a zero-to-one scale, Alex's external credit score is 0.36 against 0.60 outside the queue. Alex has 2.8 years in their current job against 5.3, still owes 40% of credit with other lenders against 16%, and paid 6.7% of past instalments late against 0.8%.

Those signs tell your reviewer what to check: income, commitments elsewhere, and what the loan is for. Then your reviewer decides: approve as applied, change the terms, ask for more evidence, or decline. The score never approves or declines anyone; people make every decision.

So how well did this ranking perform across the full test group?

**Slide 6 – Test results at 20% review (~00:45)**

Here are the results on the 5,400 past applicants never used to train the model, where 436 had repayment difficulty.

Checking a random 20% would have found about 87 of those 436 problem cases. Reviewing our model's top 20%, which is 1,080 files, found 222.

That catches 51% of all problem cases from a fifth of the applications, or two and a half times as many as random checking. For your team on the ground, about 21 in every 100 reviews find a problem case, compared with 8 in 100 under random checks. Since 20% is just one workload option, let's see how the ranking holds up at other levels.

**Slide 7 – Choosing your review budget (~01:00)**

You choose how much capacity to spend on reviews, and the ranking works at every level.

Reviewing 10% finds 144 problem cases, or 3.3 times random. Twenty percent finds 222, or 2.5 times random. Thirty percent finds 283, or 2.2 times random. Each extra slice catches fewer cases than the last, so your board can balance risk against staffing and turnaround times.

We don't know your review cost yet, so £15 per review is purely illustrative. At 20%, that comes to about £73 of review time per problem case found, against £186 under random checks. That gives you a simple rule: if finding a problem case is worth more than £73 to Asteria, the reviews more than cover their cost. We make no savings or ROI claim without your real cost and loss data. Let's see how this fits into day-to-day underwriting.

**Slide 8 – Day-to-day underwriting workflow (~01:05)**

Applying this to your 3,000 new applications splits the workload into three bands.

The top 600, your highest-risk 20%, get a full review of income, commitments, and affordability. In our test, 20.6% of that group were problem cases. The next 320 are outside the top 20% but still above the cut-off we set to catch as many problem cases as possible, a predicted risk of about 8.6%. They can get lighter checks like document verification, where 11.3% were problem cases. The remaining 2,080 follow Asteria's standard underwriting, where 4.0% were problem cases.

You might ask why we wouldn't simply decline the top 20%. About 4 in 5 weren't problem cases, so declining them would turn away good customers, and FCA creditworthiness rules require a proper check anyway. The score guides your reviewers; your people make every decision.

That brings us to fairness and the Equality Act.

**Slide 9 – Fairness checks and legal compliance (~01:20)**

We checked fairness from the start, keeping sex, age, family details, and occupation out of the score. Using sex would be direct sex discrimination under the Equality Act 2010. We tested age, family details, and occupation, and none improved results consistently, so data-protection rules say leave them out. Occupation also turned out to be the strongest stand-in for sex in the data, another reason to leave it out.

A model using every attribute sends 28.7% of men and 15.5% of women to review, a 13.2-point gap. Ours sends 23.6% of men and 18.2% of women, narrowing that gap to 5.4 points. It still finds 222 problem cases versus 232 for the all-attribute model, a difference within normal statistical variation.

Men in this data had repayment difficulty more often, 10.6% of men versus 6.8% of women in the test group, so some difference is expected. The gap is smaller, not gone, and the scores became slightly less well calibrated for each sex. That's why outcomes must be monitored by sex and age from day one.

With fairness covered, your board has two practical choices and one essential data feed.

**Slide 10 – Board choices and the essential data feed (~01:05)**

First, how should we rank the queue? Ranking by risk finds 222 problem cases. Ranking by risk times loan size covers about 55% of the money lent to problem cases against 50%, but drops to 188 cases found. We recommend ranking by risk so your team reaches the most applicants before they struggle.

Second, do you need all seven data sources on day one? Our seven-source model finds 222 cases, while a three-source version found 226. That difference is too small to call. We chose the seven-source model before we looked at the test results and didn't switch afterwards, though the three-source version is a sensible way to start if connecting all feeds is costly.

One feed isn't optional: external credit scores. Testing without them on the three-source model cut cases found from 226 to 197, or 29 fewer. Keep that feed.

To prove this safely inside Asteria before you commit, we propose a three-stage pilot.

**Slide 11 – A three-stage pilot (~00:55)**

Stage one is shadow mode: we score about 5,000 live applications until their first repayments fall due, with no change to lending decisions. Stage two is a controlled pilot comparing our ranking against your current method, with the same number of review places. Stage three is expanding, only if there's a net benefit after all running costs.

We'll judge the pilot on three measures: problem cases found per 100 reviews against your current process, the share sent to review by sex and age, and reviewer time per problem case found.

From your side, we need applications in today's format and one named contact, with no extra reviewer time. Sharing review costs, loan losses, and how often reviews change decisions lets us build the financial case together.

**Slide 12 – Why work with Group 14 (~00:55)**

Before our ask, here's why you can trust these numbers: every claim today can be checked.

We tested the model as you'd run it, using application-day data only, on 5,400 past applicants never used in training. We benchmarked against a simpler model and random checks, and when a cheaper three-source option matched our results, we told you straight.

We audited ten personal attributes before you asked, keeping sex, age, family, and occupation out of the score. Your team can run our code on your raw tables to rebuild the model, test results, and predictions.

We're equally open about the limits: results come from one historical period, and we make no savings or ROI claim until we see your cost and loss data. That leaves what Asteria gets and our ask.

**Slide 13 – What Asteria gets and our ask (~00:55)**

Here's what Asteria gets: a ranked review list for every batch of applications, a reviewer checklist of the warning signs behind each flag, a lawful design that leaves sex, age, family, and occupation out of the score while monitoring outcomes by group, and a pilot measured against your current process.

We have three asks today. First, approve a shadow-mode pilot on about 5,000 live applications, with no change to lending decisions. Second, share your review-cost and loss data so we can build the financial case together. Third, name a contact to agree success criteria before we start.

With the same review team, you can find two and a half times as many problem cases. Thank you for your time, and we're happy to take your questions.

## Likely board questions (from the script review)

- **Slide 4, row 921:** a card over its limit and 73% of past applications refused, yet only 8.6% risk. The two reasons shown are that person's strongest warning signs, but the rest of the profile pulls the overall risk down.
- **Slide 8, "risk cut-off":** about 8.6% predicted risk, the threshold chosen to catch as many problem cases as possible; it is why 920 applications sit above the cut-off while 600 form the top 20%.
- **Slide 9, the statistics in the footnote:** the difference in cases found (222 against 232) is within normal statistical variation.
- **Slide 10, 226 against 222:** too small to call; the 7-source model was chosen before the test results were seen.
- **Slide 11, how long shadow mode takes:** it depends on Asteria's monthly application volume; about 5,000 applications are needed.

