# Vibetube Ads

**Can a changing bid deliver more impressions on the same budget?**

![Dawn Cup campaign creative generated with Gemini](DawnCup.png)

I used BigQuery to analyze 54.6 million synthetic auctions across five periods of the day. When the workshop analytics agent was unavailable, I used a direct aggregate query. The bidding agent refined its strategy over three rounds. The winning policy scored **98.8 out of 100** across three simulation seeds.

## One day in the simulator

Both policies faced the same 600,000 auctions with seed 42 and a fictional $2,500 budget. No real ads were purchased.

| Strategy | Impressions | Spend | Cost per thousand |
| :--- | ---: | ---: | ---: |
| Flat | 295,323 | $738.31 | $2.50 |
| Adaptive | 493,502 | $2,499.99 | $5.07 |

The adaptive policy delivered 67.1% more impressions but cost twice as much per thousand. I would choose it for delivery against a fixed budget and test a lower bid ceiling if efficiency mattered more. Impressions do not measure unique viewers or sales.

## What failed

A separate ADK benchmark gave the final response 1.0 and the tool sequence and arguments 0.0. It failed overall. A strong simulation score does not prove that the agent followed the expected steps.

## Explore the files

Run `python policy.py` for an offline check of the bidding rules and the reported lift. The standalone adaptation uses the winning multipliers. It does not rerun the full simulator. The CSV contains the five aggregate rows. The SQL template needs a workshop table before use.

[Google codelab](https://codelabs.developers.google.com/vibetube-ads-agentic-data-engineering/instructions) · [Original simulator](https://github.com/gca-americas/vibetube-ads) · [Dawn Cup film](https://github.com/susanaef0903-source/dawn-cup-vibestudio)

Sue Fernandez Rivera · DevFest 2026
