#!/bin/bash
# 1. Create temporary variable (demonstration)
export PROJETO_HDL=Aluno_Nome
echo "Temporary Variable Value: $PROJETO_HDL"

# 2. Add to .bashrc (Permanent)
# Check if already exists to avoid duplicates
if ! grep -q "PROJETO_HDL=Aluno_Nome" ~/.bashrc; then
    echo "Appending variable to .bashrc..."
    echo 'export PROJETO_HDL=Aluno_Nome' >> ~/.bashrc
else
    echo "Variable already in .bashrc"
fi

# 3. Add alias
if ! grep -q "alias compilarhdl='make'" ~/.bashrc; then
    echo "Appending alias to .bashrc..."
    echo "alias compilarhdl='make'" >> ~/.bashrc
else
    echo "Alias already in .bashrc"
fi

# 4. Verify content of .bashrc
echo "--- .bashrc content (tail) ---"
tail -n 5 ~/.bashrc
