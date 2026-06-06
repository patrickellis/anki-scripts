
.PHONY: install generate backup clean

include .env
export

install:
	pip install -r requirements.txt

generate:
	python scripts/card-creation/english-vocabulary.py

backup:
	bash scripts/backup_anki.sh

clean:
	rm -f data/inputs/*.txt
	rm -f data/outputs/*.csv
