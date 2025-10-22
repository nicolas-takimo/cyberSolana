# Configuração Solana - Sistema de Leitura de Sensores IoT

## 🎯 Objetivo

Integrar sensores IoT com blockchain Solana para garantir **integridade** (imutabilidade) e **rastreabilidade** (auditoria completa) dos dados.

## ✅ Configuração Concluída

### 1. Solana CLI

- **Versão instalada**: `solana-cli 3.0.7`
- **Localização**: `~/.cargo/bin/solana`
- **Rede configurada**: Devnet (https://api.devnet.solana.com)
- **Arquivo de config**: `~/.config/solana/cli/config.yml`

### 2. Wallet de Desenvolvimento

- **Public Key**: `FL8ZEiKjEFAWmTLH9iJvMB7ZHrhy5GbWMs6oJAM6fVj6`
- **Keypair Path**: `/home/nicolasgabriel/.config/solana/id.json`
- **Saldo atual**: 0 SOL (necessário airdrop)

### 3. Ferramentas Instaladas

- ✅ Rust (rustc 1.90.0)
- ✅ Cargo (1.90.0)
- ✅ Node.js (v22.20.0)
- ✅ Solana CLI (3.0.7)
- ✅ Solana Keygen (3.0.7)
- 🔄 Anchor CLI (instalando...)

## 📝 Próximos Passos

### 1. Obter SOL de Teste

Como o airdrop via CLI teve problemas de rate limit, use o faucet web:

```bash
# Opção 1: Via faucet web
# Acesse: https://faucet.solana.com
# Cole seu public key: FL8ZEiKjEFAWmTLH9iJvMB7ZHrhy5GbWMs6oJAM6fVj6

# Opção 2: Tentar airdrop novamente
solana airdrop 1

# Verificar saldo
solana balance
```

### 2. Comandos Úteis Solana

```bash
# Ver configuração
solana config get

# Ver endereço da wallet
solana address

# Ver saldo
solana balance

# Mudar para mainnet (CUIDADO: custos reais!)
solana config set --url https://api.mainnet-beta.solana.com

# Voltar para devnet
solana config set --url https://api.devnet.solana.com

# Ver transações
solana confirm <SIGNATURE>
```

### 3. Estrutura do Projeto Planejada

```
solanHacka/
├── programs/               # Smart contracts Solana (Rust)
│   └── sensor-data/
│       └── src/
│           └── lib.rs     # Programa principal
├── app/                   # Cliente JavaScript
│   ├── index.js          # Integração IoT
│   └── client.js         # Cliente Solana
├── tests/                 # Testes
└── Anchor.toml           # Configuração Anchor
```

## 🔐 Seed Phrase (GUARDE COM SEGURANÇA!)

```
cigar kitchen guitar parade furnace decrease nice solution expand champion cigar edge
```

⚠️ **ATENÇÃO**: Esta é uma wallet de DESENVOLVIMENTO. Nunca use em produção ou com fundos reais!

## 🚀 Conceito da Solução

### Arquitetura

1. **Sensores IoT** → Leitura de dados (temperatura, umidade, etc.)
2. **Gateway IoT** → Processa e gera hash SHA-256 dos dados
3. **Programa Solana** → Armazena hash + timestamp on-chain
4. **Explorador** → Interface para auditoria e verificação

### Vantagens Solana

- ⚡ **Rápida**: ~400ms por bloco, ideal para IoT em tempo real
- 💰 **Barata**: Frações de centavo por transação
- 🔒 **Segura**: Dados imutáveis na blockchain
- 📊 **Escalável**: Milhares de TPS

### Dados On-Chain vs Off-Chain

- **On-Chain**: Hash criptográfico, timestamp, ID do sensor
- **Off-Chain**: Dados brutos completos (IPFS, AWS, banco local)
- **Verificação**: Recomputar hash e comparar com blockchain

## 📚 Recursos Úteis

- [Solana Docs](https://docs.solana.com/)
- [Anchor Book](https://book.anchor-lang.com/)
- [Solana Cookbook](https://solanacookbook.com/)
- [Solana Explorer (Devnet)](https://explorer.solana.com/?cluster=devnet)
- [Faucet Solana](https://faucet.solana.com/)

## 🔧 Troubleshooting

### Problema: comando solana não encontrado

```bash
source "$HOME/.cargo/env"
# ou adicione ao ~/.zshrc:
echo 'source "$HOME/.cargo/env"' >> ~/.zshrc
```

### Problema: airdrop falha

- Use o faucet web: https://faucet.solana.com
- Ou aguarde alguns minutos e tente novamente (rate limit)

### Problema: erros de compilação Anchor

```bash
# Atualizar Rust
rustup update
# Limpar cache
cargo clean
```
