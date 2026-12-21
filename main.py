import glob, json, csv
argv = glob.glob('/input/*')
json.dump(list(csv.DictReader(open(argv[0], encoding="utf-8'sig", newline=''), None, open,'')), open('out'.join(argv[0].split('in')),'at'))