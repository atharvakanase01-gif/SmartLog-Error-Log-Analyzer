import re
from collections import Counter

LEVEL = re.compile(r'\b(DEBUG|INFO|WARNING|WARN|ERROR|CRITICAL|FATAL)\b', re.I)

def analyze(text):
    counts = Counter(); errors = Counter(); records = []
    for line in text.splitlines():
        if not line.strip(): continue
        match = LEVEL.search(line)
        level = match.group().upper() if match else 'UNKNOWN'
        level = {'WARN':'WARNING','FATAL':'CRITICAL'}.get(level,level)
        counts[level] += 1
        if level in ('ERROR','CRITICAL'):
            message = line[match.end():].strip(' :|-]') or '(no message)'
            errors[message] += 1
        records.append({'level':level,'line':line})
    total = len(records)
    failures = counts['ERROR'] + counts['CRITICAL']
    return {'total':total,'failures':failures,'rate':round(100*failures/total,1) if total else 0,'counts':dict(counts),'top':errors.most_common(10),'records':records[:1000],'truncated':total>1000}
