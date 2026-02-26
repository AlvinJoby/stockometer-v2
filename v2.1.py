import pandas as pd
import yfinance as yf
from datetime import datetime
import plotly.graph_objects as go

def load_data():
     symbol = input("Enter the symbol of the company: ").strip()
     start_date = input("Enter the starting date(YYYY-MM-DD): ").strip()
     end_date = input("Enter the ending date(YYYY-MM-DD): ").strip()

     if not symbol or not start_date or not end_date:
          print("All fields are required")
          return None,None

     try:
          data = yf.download(symbol, start=start_date, end=end_date)
          
          if data.empty:
               print("No data found for the symbol with that specific timeframe!")
               return None,None
          print("Data Downloaded successfully`")

          return data,symbol
     except Exception as e:
          print("Error Occured: ",e)
          return None,None


def preprocessing(data):

     data.columns = ['_'.join(col) for col in data.columns]
     return data

def col_name(colname,symbol):
     colname = colname+"_"+symbol
     return colname

def dailyReturns(data,symbol):
     
     data['Daily Returns'] = data[col_name("Close",symbol)].pct_change()*100

def volatility(data,symbol):
     
     try:
          rollingWindow = int(input("Enter window timeframe (in days) - for volatility: "))
          data['Returns'] = data[col_name("Close",symbol)].pct_change()
          data['Volatility'] = data['Returns'].rolling(window=rollingWindow).std()
     except Exception as e:
          print("Error occured while calculating volatility!\n",e)

def cal_cagr(data,symbol):
     start_price = data[col_name("Close",symbol)].iloc[0]
     end_price = data[col_name("Close",symbol)].iloc[-1]
     start_date = data.index[0]
     end_date = data.index[-1]
     years = (end_date - start_date).days / 365.25
     print(years)
     cagr = pow((end_price/start_price),(1/years))-1
     print(f"\nThe CAGR of {symbol} in given period is {(cagr*100):.3f}%\n",)

def create_chart(data,symbol):
     fig = go.Figure(data=[go.Candlestick(
          x=data.index,
          open=data[col_name("Open",symbol)],
          high=data[col_name("High",symbol)],
          low=data[col_name("Low",symbol)],
          close=data[col_name("Close",symbol)]
     )])

     fig.update_layout(
          title=symbol+" Candlestick Chart",
          xaxis_title="Date",
          yaxis_title="Price",
          xaxis_rangeslider_visible=False
     )

     fig.show()

def main():
     data,symbol = load_data()
     if data.empty:
          print("Exiting the program from main()\n")
          return 0
     data = preprocessing(data)
     dailyReturns(data,symbol)
     volatility(data,symbol)
     
     print(data.head())
     print(data.tail())

     cal_cagr(data,symbol)
     create_chart(data,symbol)

if __name__=="__main__":
     main()