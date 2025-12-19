import sys
import requests
from bs4 import BeautifulSoup
import re
from datetime import date, timedelta, datetime


def main():
    #The idea is to return some kind of formula that look into live bitcoin data to determine, whether or not this is a good day to buy or sell bitcoin.
    #We have the bitcoin current price and the all time high to look at a drawdown from all time highs, the further we are from the all time high the better.
    #We have the number of days till the next halving which determines where we are in the cycle, a higher score for the best "season"
    #We have finally bitcoin sentiment that can be used as a proxy to a hype cycle, and it more of a short term indicator.
    #I could give a score for each part(drawdown, season, sentiment) and add those together.

    #Model Rules
    # 1. 1-100 point for drawdown from all time high
    # 2. Roughly 1430 days between two halving from 500 days till halving is perfect, 1000 days is the worst.
    # 3. Bitcoin sentiment as a score from 0-100

    #Common variables for caching data to improve performance
    price = get_bitcoin_price()
    ath, athdate = get_all_time_high()
    drawdown = round(((price-ath)/ath) * 100, 2)
    days_till_halving = get_halving_time()
    sentiment = get_bitcoin_sentiment()
    season = season_score(days_till_halving)

    #For final text
    good_or_bad = good_times_bad_times(season)
    sentiment = get_bitcoin_sentiment()
    over_under = over_or_under(sentiment)
    final = final_score(sentiment, season, drawdown)

    print("Is today a good day to buy Bitcoin? Well let me think...\n")
    #...
    print(f"Today Bitcoin's price is ${price:,}, a {drawdown}% from its all time high of ${ath:,} on {athdate.strftime('%B %#dth, %Y')}. \nIt's another {days_till_halving} days till the next Bitcoin halving, which is historically a {good_or_bad} day to buy Bitcoin. \nThe sentiment around crypto, given by the fear and greed index is {sentiment} out of 100, which means it's likely {over_under} in the short term. \nWhen I combine and weigh all of this I give buying Bitcoin today a score of {final} out of a 100\n")

    print("Disclaimer: The information provided here is for general informational purposes only and should not be considered as professional financial advice. Consult with a qualified financial advisor for advice tailored to your individual situation. We do not guarantee the accuracy or completeness of the information provided, and we are not responsible for any errors or omissions.")

# Functions for generating the right text
def over_or_under(s):
    if s < 25:
        return "oversold"
    elif s >= 25 and s <= 50:
        return "stable"
    elif s > 50:
        return "overbought"

def good_times_bad_times(season):
    if season < 25:
        return "bad"
    elif season >= 25 and season <= 50:
        return "average"
    elif season > 50:
        return "great"

# Functions for calculating whether it's a good day to buy bitcoin
def drawdown_score(price, ath, athdate):
    # Returns the current drawdown and gives a score between 0-100 (a 70% drawdown is 70 points)
    score = 100 + round(((price-ath)/ath) * 100, 2)
    return abs(score)

def season_score(days):
    #This calculated a score between 0-100 depending on the time in the bitcoin halving cycle. 100 for 500 days till the halving and 0 for 1000 days from the halving.
    #The total cycle time is roughly 1430 days, where the downtrend is shorter (500 days) as the uptrend (930 days), so the calculations are seperate
    if days <= 500 or days >= 1000:
        #This divines the uptrend and return a score between 0-1 where 500 days is the highest and 1000 the lowest.
        days -= 500
        if days <= 0:
            days += 1430
        # This should return in a days 500-930
        return round(((days-500)/930)*100, 2)
    elif days < 1000 or days > 500:
        #this divines the downtrend, and returns the lowest value 1000 days from the halving and the highest number 500 days before the halving
        return round((1-((days-500)/500))*100, 2)

def sentiment_score():
    return 100-get_bitcoin_sentiment()

def final_score(sentiment, season, drawdown):
    return int(sentiment * 0.2 + season * 0.5 + drawdown * 0.3)

# Function for getting live data from the web
def get_bitcoin_price():
    try:
        r = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
    except:
        # Raising a generic exception is case something went wrong retrieving Bitcoin price
        sys.exit("Failed to retrieve current Bitcoin price")

    json = r.json()

    return(int(json["bpi"]["USD"]["rate_float"]))

def get_halving_time():
    # This finds the current block by scraping a website called live.blockcypher.com and using beatifulsoup to parse the html.
    # This isn't a very stable solution, since it could return an unpredictive result when the layout of the site changes, but a nice chance to try out scraping in this manner for the first time.
    try:
        r = requests.get("https://live.blockcypher.com/btc/")
        soup = BeautifulSoup(r.text, "html.parser")

        #Finding the latest block
        table = soup.find("table")
        a = table.find("a")
        #This finds the first anchor tag in the table, which should correspond with the most recent block, using a regex to find the correct part of the string.
        block = re.search(r"/btc/block/([0-9]+)", str(a))
        block_height = int(block.group(1))
    except:
        sys.exit("Failed to find the number of days till the next halving")

    def get_next_halving(height):
        # Hardcoded halving blocks till 2036, could improve by using a multiple of 210000 instead of a hardcoded list
        halvings = [210000,420000,630000,840000,1050000,1260000,1470000]
        for halving in halvings:
            if halving > height:
                return halving

    blocks_till_halving = get_next_halving(block_height) - block_height
    days_till_halving = round(blocks_till_halving / 144)

    return days_till_halving


def get_all_time_high():
    # Here I'm using the coingeck api to retrieve the all time high for bitcoin, I've employed the help of chatgpt to figure out how to use this api to get this.

    url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
    params = {
        'vs_currency': 'usd',
        'days': 'max'
    }
    try:
        response = requests.get(url, params=params)
        data = response.json()
        prices = data['prices']
    except:
        sys.exit("Failed to find the Bitcoin all time high")


    all_time_high =  round(max(prices, key=lambda x: x[1])[1], 2)
    all_time_high_timestamp = max(prices, key=lambda x: x[1])[0]

    all_time_high_date = date.fromtimestamp(all_time_high_timestamp/1000)
    return int(all_time_high), all_time_high_date


def get_bitcoin_sentiment():
    #Couldn't find a simple api solution, but still wanted to use some form of sentiment.
    #Became quite a mess of a function, but managed to get to the desired value in the end.
    #Used beautifulsoup again to parse the html page and tried to zoom in slowly to the html tag that I was looking for.
    try:
        r = requests.get("https://alternative.me/crypto/fear-and-greed-index/")
        soup = BeautifulSoup(r.text, "html.parser")

        container = soup.body.div.main.section.div
        columns = container.find_all("div")[3]
        historical_values = columns.find_all("div")[2]
        fng_value = historical_values.div.div.div
        now_greed = fng_value.find_all("div")[3]
        fear_and_greed = now_greed.find_all("div")[0]
    except:
        sys.exit("Failed to find the fear and greed index")

    return int(fear_and_greed.text)


if __name__ == "__main__":
    main()

