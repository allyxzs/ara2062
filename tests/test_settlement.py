import json,os,re,threading,unittest,urllib.request
from http.server import ThreadingHTTPServer
import sys
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from settlement_notebook.core import scenario,demo,grafico_svg,DEMO
from settlement_notebook.web import PAGE
from settlement_notebook.server import make_handler
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_demo_deterministic(self): self.assertEqual(demo(),demo())
    def test_demo_values(self):
        r=demo(); self.assertEqual(r["body"],"mars"); self.assertGreater(r["closure_pct"],80)
        self.assertLess(r["makeup_kg_day"],20)
    def test_closed_loops_less_makeup(self):
        open_=scenario({**DEMO,"water_recovery":0.5}); closed=scenario({**DEMO,"water_recovery":0.99})
        self.assertLess(closed["makeup_kg_day"],open_["makeup_kg_day"])
        self.assertGreater(closed["score"],open_["score"])
    def test_moon_vs_mars_power(self):
        m=scenario({**DEMO,"body":"moon"}); ma=scenario({**DEMO,"body":"mars"})
        self.assertLess(m["power_need_kw"],ma["power_need_kw"])
        self.assertGreater(m["dose_factor"],ma["dose_factor"])
    def test_flags(self):
        r=scenario({**DEMO,"power_kw":1,"water_recovery":0.5,"food_local":0.1,"shielding_m":0.2})
        for f in ("power_deficit","water_loop_open","food_dependence","thin_shielding"):
            self.assertIn(f,r["flags"])
    def test_validation(self):
        for bad in ({**DEMO,"body":"venus"},{**DEMO,"crew":0},{**DEMO,"water_recovery":1.5},{**DEMO,"days":10}):
            with self.assertRaises(ValueError): scenario(bad)
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("ARA 2062",grafico_svg())
class Web(unittest.TestCase):
    def test_i18n_parity(self):
        m=re.search(r"const I18N=(\{.*?\});\nconst FIELDS",PAGE,re.S)
        i18n=json.loads(m.group(1))
        self.assertEqual(set(i18n),{"en","pt","es"})
        keys=set(i18n["en"])
        self.assertEqual(keys,set(i18n["pt"])); self.assertEqual(keys,set(i18n["es"]))
        self.assertIn("localStorage",PAGE); self.assertIn("data-lang=\"pt\"",PAGE)
    def test_readmes_link(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            txt=open(os.path.join(ROOT,f),encoding="utf-8").read()
            for other in ("README.md","README.pt-BR.md","README.es.md"):
                self.assertIn(other,txt)
    def test_api(self):
        srv=ThreadingHTTPServer(("127.0.0.1",0),make_handler())
        threading.Thread(target=srv.serve_forever,daemon=True).start()
        base=f"http://127.0.0.1:{srv.server_address[1]}"
        try:
            h=json.load(urllib.request.urlopen(base+"/api/health"))
            self.assertEqual(h,{"ok":True,"agente":"ara2062","porta":20620})
            d=json.load(urllib.request.urlopen(base+"/api/demo")); self.assertEqual(d["agente"],"ara2062")
            req=urllib.request.Request(base+"/api/scenario",data=json.dumps(DEMO).encode(),
                headers={"Content-Type":"application/json"},method="POST")
            r=json.load(urllib.request.urlopen(req)); self.assertIn("score",r)
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
