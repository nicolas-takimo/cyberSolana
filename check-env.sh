#!/bin/bash
# Script de Verificação do Ambiente Solana

echo "🔍 === VERIFICAÇÃO DO AMBIENTE SOLANA ==="
echo ""

# Cores
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Carregar ambiente Rust/Cargo
source ~/.cargo/env 2>/dev/null

# Função para verificar comando
check_command() {
    if command -v $1 &> /dev/null; then
        version=$($1 --version 2>&1 | head -n 1)
        echo -e "${GREEN}✓${NC} $1: $version"
        return 0
    else
        echo -e "${RED}✗${NC} $1: não instalado"
        return 1
    fi
}

# Verificar ferramentas
echo "📦 Ferramentas Instaladas:"
check_command rustc
check_command cargo
check_command node
check_command npm
check_command solana
check_command anchor
echo ""

# Verificar configuração Solana
echo "⚙️  Configuração Solana:"
if [ -f ~/.config/solana/cli/config.yml ]; then
    echo -e "${GREEN}✓${NC} Arquivo de configuração encontrado"
    solana config get 2>/dev/null | grep -E "RPC URL|Keypair Path|Commitment"
else
    echo -e "${RED}✗${NC} Arquivo de configuração não encontrado"
fi
echo ""

# Verificar wallet
echo "💰 Wallet:"
if [ -f ~/.config/solana/id.json ]; then
    echo -e "${GREEN}✓${NC} Keypair encontrado"
    pubkey=$(solana address 2>/dev/null)
    echo "   Public Key: $pubkey"
    
    balance=$(solana balance 2>/dev/null)
    if [ $? -eq 0 ]; then
        echo "   Saldo: $balance"
    else
        echo -e "   ${YELLOW}⚠${NC} Não foi possível obter o saldo"
    fi
else
    echo -e "${RED}✗${NC} Keypair não encontrado"
fi
echo ""

# Verificar dependências Node.js
echo "📚 Dependências Node.js:"
if [ -f package.json ]; then
    echo -e "${GREEN}✓${NC} package.json encontrado"
    if [ -d node_modules ]; then
        echo -e "${GREEN}✓${NC} node_modules instalado"
        if [ -d node_modules/@solana/web3.js ]; then
            echo -e "${GREEN}✓${NC} @solana/web3.js instalado"
        else
            echo -e "${RED}✗${NC} @solana/web3.js não instalado"
        fi
    else
        echo -e "${RED}✗${NC} node_modules não instalado (execute: npm install)"
    fi
else
    echo -e "${RED}✗${NC} package.json não encontrado"
fi
echo ""

# Verificar arquivos do projeto
echo "📁 Arquivos do Projeto:"
files=(
    "README.md"
    "SOLANA_SETUP.md"
    "client.js"
    "iot_gateway.py"
    "package.json"
)

for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo -e "${GREEN}✓${NC} $file"
    else
        echo -e "${RED}✗${NC} $file"
    fi
done
echo ""

# Resumo
echo "📊 === RESUMO ==="
echo ""
echo "Para testar o sistema:"
echo "  1. Obter SOL de teste: https://faucet.solana.com"
echo "  2. Executar cliente JS: node client.js"
echo "  3. Executar gateway IoT: ./iot_gateway.py"
echo ""
echo "Próximos passos:"
echo "  1. Criar programa Anchor: anchor init sensor-data"
echo "  2. Desenvolver smart contract"
echo "  3. Deploy na devnet: anchor deploy"
echo ""
