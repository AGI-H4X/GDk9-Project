.PHONY: test compile ci

test:
	python3 -m unittest discover -s tests -p "test_*.py"

compile:
	python3 -m py_compile gdk9_pipeline.py gdk9_program.py telegram_gdk9_bot.py

ci: test compile
