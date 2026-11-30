# Procurement price and delivery

> Synthetic case study. The data is fictional and was generated for this project. Analysis in Python (pandas); a Power BI draft is also included but not tested (see "Power BI status").

## Business question
Which suppliers combine higher receipt cost with delivery shortfalls?

## Key findings
- **Spend:** EGP 823,800 on received material, **EGP 16,500 above standard** (2.0%). 40.9% of delivered lines were on time overall, and 88.9% of ordered kg was received.
- **SUP-B is the weakest on delivery and the largest in EGP:** price variance EGP 6,400, on-time rate 35.7%, fill rate 86.0%.
- **SUP-C has the highest price variance rate:** +2.64% of standard cost (EGP 6,300).
- **SUP-A is the best on all three:** +1.36% (EGP 3,800), 46.7% on time, 90.8% fill rate.
- **Packaging stands out by material:** +8.3% over standard (EGP 6,000 on a small spend). Resin is the largest in EGP (6,500) but only +1.2%.
- **Price variance is rising:** EGP 3,900 in July, 5,000 in August, 7,600 in September.
- Delays are short everywhere (average 1.1 to 1.2 days per delivered line). Four lines were not delivered.

![supplier scorecard](images/supplier_scorecard.svg)

## Method
Receipt-price variance = received kg x (actual price - standard price), kept separate from consumed-material variance. On-time rate uses delivered lines only. Fill rate = received kg / ordered kg, so undelivered lines count as zero received.

## Validation
`analysis.py` asserts 48 unique PO lines, receipt spend of 823,800 and price variance of 16,500. The checks pass.

## What I would check next
1. Ask SUP-B for the reasons behind late and short deliveries.
2. Check Packaging prices against the standard: 8% is a large gap.
3. Find out what changed in September.

## Limits
Small synthetic sample (16 lines per supplier). No supplier fault, realised savings or contract terms are implied. A 1 to 2 day delay may or may not matter for a real plant.

## Files
`Synthetic_Inputs.xlsx`, `analysis.py`, `Queries.pq`, `Measures.dax`, build guide, `.pbix` draft.

## Run it
```
pip install -r requirements.txt
python analysis.py
```
Reads `Synthetic_Inputs.xlsx`, runs the checks, prints the tables, and writes the CSV summaries and the charts in `images/`.

## Power BI status
A generated `.pbix` draft is included. It has not been opened or tested in Power BI Desktop, and the M and DAX in `Queries.pq` and `Measures.dax` have not been run there. Relationships, refresh, visuals and slicers still need native testing. Every number in this README comes from `analysis.py` (pandas), not from Power BI.

---
Synthetic data, prepared with assistant support. Not prior independent work and not a real company engagement. No employer or customer data is included.
