"""The One Reply That Ends Any Group-Chat Argument - make.fun entry."""
import os
LINE='Official ruling: whoever sends the next message is volunteering to host, cook, and apologize to Grandma.'
assert 1 <= len(LINE) <= 200 and "\n" not in LINE
os.makedirs("/output",exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(LINE+"\n")
