.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2062 demo
grafico:
	./bin/ara2062 grafico assets/grafico.svg
serve:
	./bin/ara2062 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2062 grafico /tmp/ara2062-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2062-grafico-check.svg
	./bin/ara2062 demo > /dev/null
	./bin/ara2062 scenario exemplo/settlement.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
