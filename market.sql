SELECT daypart, COUNT(*) AS auctions,
       ROUND(AVG(competitor_highest_bid_cpm),2) AS avg_competitor_cpm,
       ROUND(APPROX_QUANTILES(competitor_highest_bid_cpm,100)[OFFSET(90)],2) AS market_p90_cpm,
       ROUND(AVG(win)*100,1) AS win_rate_pct
FROM `YOUR_PROJECT.vibetube_telemetry.auction_events`
GROUP BY daypart ORDER BY market_p90_cpm DESC
