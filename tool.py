import json,math
def project(initial,rate,years):
    if isinstance(years,bool) or not isinstance(years,int) or not 0<=years<=100:
        raise ValueError("years must be 0..100")
    if not math.isfinite(initial) or initial<0 or not math.isfinite(rate) or not -1<=rate<=1:
        raise ValueError("invalid population or rate")
    return [(i,initial*(1+rate)**i) for i in range(years+1)]
def compare(initial,rates,years):
    if not rates:raise ValueError("no scenarios")
    return {name:project(initial,rate,years) for name,rate in sorted(rates.items())}
if __name__=="__main__":
    print(json.dumps(compare(10000,{"flat":0,"growth":.01,"decline":-.01},5),indent=2))
