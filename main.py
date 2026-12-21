import glob, json, csv
argv = glob.glob('/input/*')
json.dump(list(csv.DictReader(open(argv[0], encoding="utf-8'sig", newline='\n'), None, open,'')), open(argv[0].replace('in','out'),'a'))