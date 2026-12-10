import os
import time
from twelvedata import TDClient
from dotenv import load_dotenv

messages_history = []

def on_event(event):
    print(event) # prints out the data record (dictionary)
    messages_history.append(event)

load_dotenv()
td = TDClient(apikey=os.getenv("TWELVE_DATA_API_KEY"))
ws = td.websocket(symbols=["BTC/USD", "ETH/USD"], on_event=on_event)
ws.subscribe(['ETH/BTC', 'AAPL'])
ws.connect()
while True:
    print('messages received: ', len(messages_history))
    ws.heartbeat()
    time.sleep(10)

