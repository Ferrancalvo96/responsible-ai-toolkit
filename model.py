import json

def audit(rows):
    groups={}
    for group,y,p in rows:
        if y not in (0,1) or p not in (0,1):
            raise ValueError("Binary labels required")
        groups.setdefault(group,[]).append((y,p))
    if len(groups)<2:
        raise ValueError("At least two groups required")
    result={}
    for group,items in groups.items():
        positives=sum(y for y,p in items)
        result[group]={"n":len(items),"selection_rate":sum(p for y,p in items)/len(items),"true_positive_rate":sum(y*p for y,p in items)/positives if positives else None}
    def gap(key):
        values=[v[key] for v in result.values()]
        return max(values)-min(values) if all(v is not None for v in values) else None
    return {"groups":result,"demographic_parity_gap":gap("selection_rate"),"equal_opportunity_gap":gap("true_positive_rate")}

if __name__=="__main__":
    print(json.dumps(audit([("A",1,1),("A",0,1),("B",1,0),("B",0,0)]),indent=2))
