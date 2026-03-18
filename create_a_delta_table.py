from deltalake import write_deltalake, DeltaTable
import pandas as pd


# write a new
df = pd.DataFrame({"num": [1, 2, 3], "letter": ["a", "b", "c"]})
print(df.columns)
# write_deltalake("tmp/some-table", df, partition_by="letter")

# update
dt = DeltaTable("tmp/some-table")
dt.create_checkpoint()
df = dt.to_pandas()
df = pd.concat([df, df])
df = df.reset_index()
print(df)
write_deltalake(
    "tmp/some-table", df[["num", "letter"]], partition_by="letter", mode="append"
)
