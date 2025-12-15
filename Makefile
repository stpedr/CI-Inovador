# ==============================================================================
# Makefile para Configuração do Projeto
# Comandos principais: setup-conda, setup-venv, setup, clean
# ==============================================================================

# Define o nome do ambiente virtual/Conda
ENV_NAME = projeto_ci_env
PYTHON_BIN_CONDA = $(shell conda run -n $(ENV_NAME) which python)
PYTHON_BIN_VENV = .venv/bin/python
SETUP_SCRIPT = setup_repo.py

.PHONY: all setup setup-conda setup-venv run clean

# Meta-alvo padrão que usa o setup preferencial (Conda)
all: setup

# ------------------------------------------------------------------------------
# 1. Configuração do Ambiente
# ------------------------------------------------------------------------------

# Configuração usando Conda/Mamba (Recomendado se usar Anaconda)
setup-conda:
	@echo "--- 📦 Verificando/Criando ambiente Conda: $(ENV_NAME) ---"
	# Verifica se o Conda está disponível
	@command -v conda >/dev/null 2>&1 || { echo >&2 "Conda não encontrado. Tente 'setup-venv'."; exit 1; }
	
	# Cria o ambiente se não existir. Instala o Python 3.10
	conda create -n $(ENV_NAME) python=3.10 -y || true
	
	@echo "--- ⚙️ Instalando dependências no ambiente Conda ---"
	# Aqui você listaria as dependências reais do seu projeto
	conda run -n $(ENV_NAME) pip install --upgrade pip

# Configuração usando Venv (Alternativa Padrão)
setup-venv:
	@echo "--- 📦 Criando ambiente virtual Venv: .venv ---"
	python -m venv .venv
	@echo "--- ⚙️ Instalando dependências no ambiente Venv ---"
	$(PYTHON_BIN_VENV) -m pip install --upgrade pip

# Alvo genérico para rodar o setup
setup: setup-conda

# ------------------------------------------------------------------------------
# 2. Execução do Script de Setup
# ------------------------------------------------------------------------------

run:
	@echo "--- 🚀 Executando o script de setup ---"
	# Tenta executar primeiro no ambiente Conda, depois no Venv, senão usa o Python padrão.
	@if [ -d "$$(conda info --base)/envs/$(ENV_NAME)" ]; then \
		echo "Executando em ambiente Conda..."; \
		conda run -n $(ENV_NAME) python $(SETUP_SCRIPT); \
	elif [ -d ".venv" ]; then \
		echo "Executando em ambiente Venv..."; \
		$(PYTHON_BIN_VENV) $(SETUP_SCRIPT); \
	else \
		echo "Executando com Python padrão..."; \
		python $(SETUP_SCRIPT); \
	fi

# ------------------------------------------------------------------------------
# 3. Limpeza
# ------------------------------------------------------------------------------

# Remove o ambiente Conda e a pasta .venv
clean:
	@echo "--- 🗑️ Removendo ambientes virtuais ---"
	# Remove ambiente Conda (se existir)
	conda env remove -n $(ENV_NAME) -y || true
	
	# Remove ambiente Venv (se existir)
	rm -rf .venv || true
	@echo "Limpeza concluída."