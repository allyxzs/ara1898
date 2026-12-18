.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1898 demo
grafico:
	./bin/ara1898 grafico assets/grafico.svg
serve:
	./bin/ara1898 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1898 grafico /tmp/ara1898-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1898-grafico-check.svg
	./bin/ara1898 demo > /dev/null
	./bin/ara1898 search exemplo/glossary.json passagem > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
