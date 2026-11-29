# Coronavirus Twitter Hashtag Analysis

This is an analysis of all (~1.3 billion) geotagged tweets from 2020, tracking coronavirus-related hashtags by language, country, and day.

## About

This project looks into posts covering the covid-19 pandemic on twitter. The dataset used has around 1.3 billion tweets, thus I utilized map reduce and CMC's 80 core computer to run tasks in parallel in order to complete the analysis.

## Results

`#coronavirus` was used mostly in English and Spanish, and mostly from the US, India, and the UK.

![#coronavirus by language](img/reduced.lang_coronavirus.png)
![#coronavirus by country](img/reduced.country_coronavirus.png)

`#코로나바이러스` (Korean for "coronavirus") was used almost entirely in Korean, from South Korea.

![#코로나바이러스 by language](img/reduced.lang_korean.png)
![#코로나바이러스 by country](img/reduced.country_korean.png)

Hashtag use spiked from March to April 2020, when the pandemic was declared and stay at home orders began in many US states. Usage of these hashtags dropped, correlating with the lifting of California stay at home orders in June of 2020. One thing to point out is that the Korean hashtag usage stayed low and stable, with no spiking.

![Hashtag use over 2020](img/alternative_reduce.png)
