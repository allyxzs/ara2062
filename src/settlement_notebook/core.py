"""ARA 2062 core: Moon/Mars settlement resource-loop scenarios (pure, testable)."""
import math
WATER_KG=4.2      # gross water use per person/day (drinking, hygiene, food prep)
OXYGEN_KG=0.84    # oxygen consumed per person/day
FOOD_KG=0.62      # dry food mass per person/day
DEMO={"body":"mars","crew":24,"days":900,"water_recovery":0.94,"air_recovery":0.91,
      "food_local":0.55,"power_kw":95,"shielding_m":1.8}

def _num(data,key,lo,hi):
    v=data.get(key)
    if isinstance(v,bool) or not isinstance(v,(int,float)):
        raise ValueError(f"{key} must be a number")
    if not (lo<=v<=hi):
        raise ValueError(f"{key} must be between {lo} and {hi}")
    return float(v)

def scenario(data):
    if not isinstance(data,dict): raise ValueError("input must be a JSON object")
    body=data.get("body")
    if body not in ("moon","mars"): raise ValueError("body must be 'moon' or 'mars'")
    crew=int(_num(data,"crew",1,500)); days=int(_num(data,"days",30,3650))
    wr=_num(data,"water_recovery",0,0.99); ar=_num(data,"air_recovery",0,0.99)
    fl=_num(data,"food_local",0,1); power=_num(data,"power_kw",0,5000)
    shield=_num(data,"shielding_m",0,10)
    makeup_day=crew*(WATER_KG*(1-wr)+OXYGEN_KG*(1-ar)+FOOD_KG*(1-fl))
    gross_day=crew*(WATER_KG+OXYGEN_KG+FOOD_KG)
    closure=1-makeup_day/gross_day
    power_need=(10+1.6*crew)*(1.25 if body=="mars" else 1.0)
    margin=power-power_need
    dose=math.exp(-1.2*shield)*(1.0 if body=="mars" else 1.35)
    power_score=max(0.0,min(1.0,0.5+margin/max(power_need,1)))
    shield_score=max(0.0,min(1.0,1-dose))
    resilience=max(0.0,min(1.0,closure-(days/3650)*0.15))
    score=round(100*(0.45*closure+0.25*power_score+0.20*shield_score+0.10*resilience),1)
    band="robust" if score>=75 else "developing" if score>=50 else "fragile"
    flags=[]
    if margin<0: flags.append("power_deficit")
    if wr<0.90: flags.append("water_loop_open")
    if fl<0.5: flags.append("food_dependence")
    if shield<1.0: flags.append("thin_shielding")
    if days>720 and closure<0.95: flags.append("long_mission")
    metrics=[
      {"key":"closure","value":round(closure*100,1),"pct":round(closure*100,1),"display":f"{closure*100:.1f}%"},
      {"key":"makeup_day","value":round(makeup_day,2),"pct":round(100*(1-closure),1),"display":f"{makeup_day:.2f} kg"},
      {"key":"makeup_total","value":round(makeup_day*days,1),"pct":min(100,makeup_day*days/200),"display":f"{makeup_day*days:,.0f} kg"},
      {"key":"power_need","value":round(power_need,1),"pct":min(100,power_need/2),"display":f"{power_need:.1f} kW"},
      {"key":"power_margin","value":round(margin,1),"pct":round(power_score*100,1),"display":f"{margin:+.1f} kW"},
      {"key":"dose","value":round(dose,3),"pct":round(shield_score*100,1),"display":f"x{dose:.3f}"},
    ]
    phases=[{"key":"outpost","value":max(4,crew//4),"display":str(max(4,crew//4))},
            {"key":"expansion","value":crew,"display":str(crew)},
            {"key":"self_sustaining","value":crew*3,"display":str(crew*3)}]
    return {"agente":"ara2062","body":body,"crew":crew,"days":days,"score":score,"band":band,
            "closure_pct":round(closure*100,1),"makeup_kg_day":round(makeup_day,2),
            "makeup_kg_total":round(makeup_day*days,1),"power_need_kw":round(power_need,1),
            "power_margin_kw":round(margin,1),"dose_factor":round(dose,3),
            "metrics":metrics,"phases":phases,"flags":flags}

def demo():
    return scenario(dict(DEMO))

def grafico_svg():
    r=demo(); bars=[("Water loop",94),("Air loop",91),("Food local",55),("Overall closure",r["closure_pct"])]
    rows=""
    for i,(label,val) in enumerate(bars):
        y=70+i*64; w=val*5.2
        rows+=f'<text x="30" y="{y+22}" fill="#eef1f8" font-size="19" font-family="sans-serif">{label}</text>'
        rows+=f'<rect x="230" y="{y}" width="520" height="30" rx="15" fill="#ffffff22"/>'
        rows+=f'<rect x="230" y="{y}" width="{w:.1f}" height="30" rx="15" fill="#fbbf24"/>'
        rows+=f'<text x="{240+w:.0f}" y="{y+22}" fill="#fbbf24" font-size="19" font-family="sans-serif">{val:.0f}%</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 360">'
      '<rect width="860" height="360" rx="24" fill="#0a0d14"/>'
      '<text x="30" y="42" fill="#fbbf24" font-size="25" font-weight="bold" font-family="sans-serif">ARA 2062 — demo loop closure (Mars, crew 24)</text>'
      +rows+'</svg>\n')
