#!/bin/bash
# Script para executar a aplicação Flask

cd "$(dirname "$0")"
source venv/bin/activate
python app.py

