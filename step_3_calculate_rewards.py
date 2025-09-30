from utils import read_json_file, write_json_file

# IDE bármi jöhet
my_token0_amount = 1.0    # pl 1 ETH
my_token1_amount = 0.06   # pl  0.06 BTC
daily_volume_usd = 10_000_000
fee_rate = 0.003          # Uniswap v2 fee constans

def main():
    pools = read_json_file("data/", "structured_pools_v2.json")
    results = []

    for pool in pools:
        try:
            reserve0 = pool["reserves"]["token0"]
            reserve1 = pool["reserves"]["token1"]

            share0 = my_token0_amount / reserve0
            share1 = my_token1_amount / reserve1
            my_share = min(share0, share1)

            my_daily_fees_usd = my_share * daily_volume_usd * fee_rate

            pool_result = {
                **pool,
                "my_share_percent": my_share * 100,
                "est_daily_fees_usd": my_daily_fees_usd
            }
            results.append(pool_result)
        except Exception as e:
            print(f"Error processing pool {pool['pool_address']}: {e}")

    write_json_file("data/", "pool_shares_v2.json", results)
    print(f"Calculated shares for {len(results)} pools")


if __name__ == "__main__":
    main()
