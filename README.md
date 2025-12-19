 # To buy or not to buy Bitcoin
    #### Video Demo:  https://youtu.be/0q0WB7jf-oU
    #### Description:

    This project uses live data from the web, through api's and web scraping to calculate whether or not it is a good time to buy Bitcoin. I have a great interest in Bitcoin and liked the Bitcoin challenge in problem set 4, so I thought it would be a nice idea to take that to the next level. My program answers a simple question, with a complicated answer. Is today a good time to buy Bitcoin?

    It answers this question by looking at three sources of data. First there is an idea that Bitcoin's price is cyclical, and goes through a rougly four year cycle based on the Bitcoin halving (The moment in time, where the supply of new Bitcoin that is mined in each block is cut in half). Between each halving there are 210000 blocks in the Bitcoin blockchain. My program uses the last found block to calculate where we are in the cycle and generates a score from 1-100 depending on where we are today. It uses historical data, to estimate that for instance, roughly 500 days before and 500 days after the halving, the price goes up for instance.

    Secondly, the program looks at the highest recorded Bitcoin price and determines how deep the drawdown is from that point. A 70% drawdown gives a score of 70.

    Thirdly, the program looks at the sentiment around crypto or the "fear and greed index". There a many differrent versions, but I scraped mine from "https://alternative.me/crypto/fear-and-greed-index/". This too results in a score between 1-100.

    Finally I calulate the final score by giving the seasonality a .5, the sentiment a .2 and the drawdown a .3 weighting. I provide an adaptive explanation how this number is calculated and a financial disclaimer.

   ### Takeaways
    I wanted to learn something new and getting data from the web using web scraping rather than an api was that for me. I also learned a new library with beautifulsoup. Though getting data using a web scraper was a nice exersize, I recognize that it is not a very stable solution. So perhaps I could improve this project in the future. I also leaned some small new things like how to inverse an integer from negative to positive using abs.

    I had some difficulty especially with the season_score function and had to come back to it a couple of times. It required calculations and logic that took me a little while to get right. I don't have much of a background in math, which would probably help. I needed to return a score from 0-100 depending on the days till the next halving. The problem was that the score should go up faster in the downtrend, since it's shorter than in the rest of the cycle. I finally used some logic to seperate the days where the score should dynamically change with one speed and one with a second speed.

    I didn't set out to use web scraping as a solution to get a "fear and greed" number and a most recent block height number, but I couldn't find a free api so this was another approach. Though I recognize the instability of getting data from a website that could change it's layout, causing the data to come back differently or not at all. It's not a project that is going to be used in reality in the future by a lot of people. It did give me the chance to learn a new skill, and it wasn't easy arriving at the correct data from the website. I finally employed chatgpt for a little bit to help me with the use of beautiful soup, which is another nice thing to get familiar with.

    Finally I found my program in the end to be quite slow, since I used to call the api and web data in more than one place, so I refactored to make sure the data was cached once and the variables used in the rest of the program.

    This is the most complicated program I've thought out and built myself and I feel I took a big step in becoming a programmer because of it.
