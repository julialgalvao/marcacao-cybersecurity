#!/bin/bash
echo "Rodando exemplos vulneráveis..."
python3 vulnerable/sql_injection.py || true
python3 vulnerable/access_control.py || true
python3 vulnerable/unsafe_deserialize.py || true
python3 vulnerable/command_injection.py || true

echo "Rodando exemplos seguros..."
python3 secure/sql_injection_fixed.py || true
python3 secure/access_control_fixed.py || true
python3 secure/safe_deserialize.py || true
python3 secure/command_injection_fixed.py || true
