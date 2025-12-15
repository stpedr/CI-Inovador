import os

# --- Definição da Estrutura de Pastas ---
# A lista contém os caminhos de pastas que serão criados
FOLDERS_TO_CREATE = [
    ".github",
    "docs",
    "Reports",
    "src",
    
    # Unidade 1
    "Units/Unit-1-Linux/Experiments",
    "Units/Unit-1-Linux/Documentation",
    
    # Unidade 2
    "Units/Unit-2-Digital-Electronics/Experiments",
    "Units/Unit-2-Digital-Electronics/Documentation",
    
    # Unidade 3
    "Units/Unit-3-CMOS/Experiments",
    "Units/Unit-3-CMOS/Documentation",
    
    # Unidade 4
    "Units/Unit-4-VLSI-Submicron/Experiments",
    "Units/Unit-4-VLSI-Submicron/Documentation",
]

# --- Definição do Conteúdo dos Arquivos ---

# Conteúdo base para o README.md
README_CONTENT = """# TÍTULO DO PROJETO DE EQUIPE

## 🚀 Visão Geral
Este repositório suporta o projeto de equipe focado nas unidades de (Unidade 1 - Básico de Linux, Unidade 2 - Introdução a Eletrônica Digital, etc.).

O objetivo é dividir tarefas, documentar experimentos e compilar relatórios por unidade.

## 👥 Equipe
* Membro 1: [Seu Nome Aqui]
* Membro 2: [Nome do Colega]
* Membro 3: [Nome do Colega]
* Membro 4: [Nome do Colega]

## 🏗️ Estrutura do Repositório
* `Units/`: Pasta de trabalho principal, dividida por unidade.
* `Reports/`: Relatórios finais em PDF por unidade.
* `docs/`: Documentação geral (Guia de Estilo, Padrões de Código).

## 💡 Fluxo de Trabalho (Git Flow)
1. Crie uma **Issue** para a sua tarefa.
2. Crie um ramo (`feature/`) a partir de `develop`.
3. Complete o trabalho e faça commits.
4. Abra um **Pull Request (PR)** para `develop`, referenciando a Issue.
5. Peça revisão a um colega antes de mesclar (merge).
"""

# Conteúdo base para o .gitignore (focado em Python e arquivos de projeto)
GITIGNORE_CONTENT = """# Logs e binários
*.log
*.bak
*.swp
*.o
*.a

# Python
__pycache__/
*.pyc
venv/
.venv/
.pytest_cache/

# Documentos
*.aux
*.out
*.toc
# Arquivos de editores de texto/IDE (ex: VS Code)
.vscode/
"""

# Conteúdo simples para um arquivo LICENSE (pode ser ajustado para MIT, GPL, etc.)
LICENSE_CONTENT = """Direitos Autorais (c) [Ano Atual] [Seu Nome/Nome da Equipe]

Todos os direitos reservados.
"""

# --- Funções de Criação ---

def create_project_structure(folders):
    """Cria a estrutura de diretórios."""
    print("Iniciando a criação da estrutura de pastas...")
    created_count = 0
    
    for path in folders:
        try:
            os.makedirs(path, exist_ok=True)
            print(f"Diretório criado: {path}")
            created_count += 1
        except OSError as e:
            print(f"ERRO ao criar o diretório {path}: {e}")
            
    print(f"Total de diretórios criados/existentes: {created_count}")

def create_essential_files():
    """Cria os arquivos essenciais com conteúdo inicial."""
    print("\nIniciando a criação dos arquivos essenciais...")
    
    files_to_create = {
        "README.md": README_CONTENT,
        ".gitignore": GITIGNORE_CONTENT,
        "LICENSE": LICENSE_CONTENT,
    }
    
    for filename, content in files_to_create.items():
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content.replace("[Ano Atual]", "2025")) # Substitui a tag de ano
            print(f"Arquivo criado: {filename}")
        except Exception as e:
            print(f"ERRO ao criar o arquivo {filename}: {e}")
            
    print("Criação de arquivos concluída.")

# --- Execução do Script ---
if __name__ == "__main__":
    create_project_structure(FOLDERS_TO_CREATE)
    create_essential_files()
    print("-" * 30)
    print("Setup inicial do repositório concluído.")