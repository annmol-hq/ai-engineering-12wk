import pandas as pd
rows=[ {"task": "W01-T01", "done": True}, {"task": "W01-T02", "done": True},]
df=pd.DataFrame(rows)
df.to_csv("notes/python-check/tasks.csv", index=False)
print(pd.read_csv("notes/python-check/tasks.csv"))
