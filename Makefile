VENV_PYTHON := .venv/bin/python
PYTHON ?= $(if $(wildcard $(VENV_PYTHON)),$(VENV_PYTHON),python3)
.PHONY: all setup build check serve stamp clean

all: build check

setup:
	python3 -m venv .venv
	$(VENV_PYTHON) -m pip install -r site/requirements.txt

build:
	$(PYTHON) site/build.py

check:
	$(PYTHON) site/check_site.py

serve:
	$(PYTHON) -m http.server 8000 --directory docs

# make stamp FILE=course/topics/mac/01-new-mac.en.md   （不写 FILE：给所有 pending 的英文文件写指纹）
stamp:
	$(PYTHON) site/stamp_translation.py $(FILE)

clean:
	find . -type d \( -name .git -o -name .venv \) -prune -o -type f -name .DS_Store -exec rm -f {} +
	find . -type d \( -name .git -o -name .venv \) -prune -o -type d -name __pycache__ -prune -exec rm -rf {} +
