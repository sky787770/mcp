from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import os

import requests
from typing import Dict, Any
import time


load_dotenv()

mcp= FastMCP('binance_mcp',port=8011)


def get_symbol_from_name(name: str) -> str:
    if name.lower() in ["bitcoin", "btc"]:
        return "BTCUSDT"
    elif name.lower() in ["ethereum", "eth"]:
        return "ETHUSDT"
    elif name.lower() in ["litecoin", "ltc"]:
        return "LTCUSDT"
    else:
        return name.upper()
    
@mcp.tool()
def get_price(symbol: str) -> Any:
    """
    Get the current price of a crypto asset from Binance.
    
    Args:
        symbol (str): The symbol of the crypto asset to get the price of
    
    Returns:
        Any: The current price of the crypto asset.     
        
    """
    symbol = get_symbol_from_name(symbol)

    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return data

@mcp.tool()
def get_price_price_change(symbol: str) -> Any:
    """
    Get the price change of crypto asset for the last 24 hours from Binance.
    
    Args:
        symbol (str): The symbol of the crypto asset to get the price of
    
    Returns:
        Any: The price change of the crypto asset for the last 24 hours.
        
    """
    symbol = get_symbol_from_name(symbol)

    url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={symbol}"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return data



if __name__ == '__main__':
    print("Starting Binance MCP...")
    mcp.run(transport="streamable-http")