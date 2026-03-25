import sys

import pandas as pd

print('Arguments', sys.argv)

month = int(sys.argv[1])

df = pd.DataFrame({"day": [1, 2], "number_pass": [3, 4]})
df['month'] = month 
print(df.head())

df.to_parquet(f"output{month}.parquet")


print('Hello pipeline', f'month={month}')