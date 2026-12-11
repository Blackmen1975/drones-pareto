# En Linux o Mac:  make run   |   En Windows sin make:  python main.py instances/ejemplo_mini.json
run:
	python main.py instances/ejemplo_mini.json
experimentos:
	python generar_instancias.py && python experimentos.py
