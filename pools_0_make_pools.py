from web3 import Web3, HTTPProvider
from utils import eth_node_url, read_json_file, write_json_file
import json

web3 = Web3(HTTPProvider(eth_node_url))
factory_address_v2 = Web3.to_checksum_address('0x5C69bEe701ef814a2B6a3EDD4B1652CB9cc5aA6f')  
factory_abi_v2 = json.load(open('./abis/UniswapV2Factory.json'))  
factory_contract_v2 = web3.eth.contract(address=factory_address_v2, abi=factory_abi_v2)

def get_v2_pool_address(tokenA, tokenB):
    try:
        pool_address = factory_contract_v2.functions.getPair(
            Web3.to_checksum_address(tokenA), 
            Web3.to_checksum_address(tokenB)
        ).call()

        if pool_address != '0x0000000000000000000000000000000000000000':
            return pool_address
        else:
            return None
    except Exception as e:
        print(f"Error fetching pool for {tokenA} and {tokenB}: {e}")
        return None

    
tokens = read_json_file('./data/', 'ERC20_tokens_v2.json')
found_pools_v2 = []

for i in range(len(tokens)):
    for j in range(i + 1, len(tokens)):
        tokenA = tokens[i]
        tokenB = tokens[j]
        
        print(f"Checking pool for {tokenA['symbol']} and {tokenB['symbol']}...")
        
        pool_address = get_v2_pool_address(tokenA['address'], tokenB['address'])
        
        if pool_address:
            pool_info = {
                "tokenA": tokenA["symbol"],
                "tokenB": tokenB["symbol"],
                "tokenA_address": tokenA["address"],
                "tokenB_address": tokenB["address"],
                "pool_address": pool_address
            }
            found_pools_v2.append(pool_info)
            write_json_file('./data/', 'found_pools_v2.json', found_pools_v2)
            print(f"Found pool for {tokenA['symbol']} and {tokenB['symbol']}: {pool_address}")
        else:
            print(f"No pool found for {tokenA['symbol']} and {tokenB['symbol']}.")
            
