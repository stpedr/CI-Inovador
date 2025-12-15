# Relatório de Configuração de Ambiente

Este documento descreve os passos realizados para configurar variáveis de ambiente e aliases no Linux (WSL).

## 1. Criação de Variável Temporária
Para criar uma variável válida apenas na sessão atual:
```bash
export PROJETO_HDL=Aluno_Nome
```

## 2. Edição do .bashrc (Permanente)
Para tornar a variável e o alias permanentes, os seguintes comandos foram adicionados ao arquivo `~/.bashrc`:

**Comando de edição:**
```bash
echo 'export PROJETO_HDL=Aluno_Nome' >> ~/.bashrc
echo "alias compilarhdl='make'" >> ~/.bashrc
```

## 3. Recarregamento das Configurações
Para aplicar as mudanças na sessão atual sem reiniciar o terminal:
```bash
source ~/.bashrc
```

## 4. Verificação
Para confirmar que as configurações foram aplicadas:

**Verificar Variável:**
```bash
echo $PROJETO_HDL
# Saída esperada: Aluno_Nome
```

**Verificar Alias:**
```bash
alias compilarhdl
# Saída esperada: alias compilarhdl='make'
```

---
*Nota: O arquivo .bashrc original foi salvo como backup em `tarefa 2/bashrc_backup`.*
