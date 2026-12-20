import csv, json, glob
for row in glob.glob('/input/*'): json.dump(list(csv.DictReader(open(row, encoding='utf-8-sig', newline=''), None, None,'')), open(row.replace('in','out'),'a'))