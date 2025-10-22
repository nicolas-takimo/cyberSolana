# 🔐 Sistema de Leitura de Sensores IoT com Solana

Sistema de rastreabilidade e integridade de dados de sensores IoT utilizando blockchain Solana para garantir **imutabilidade** e **auditoria completa**.

## 🎯 Objetivo

Integrar sensores IoT com blockchain Solana para:

- ✅ **Integridade**: Dados imutáveis através de hashes criptográficos
- ✅ **Rastreabilidade**: Histórico completo e auditável de todas as leituras
- ✅ **Eficiência**: Custo baixíssimo (~$0.0005 por registro)
- ✅ **Velocidade**: Confirmações em ~400ms

## 🏗️ Arquitetura

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  Sensores   │────▶│   Gateway    │────▶│   Solana    │
│  IoT (DHT)  │     │  (Rasp Pi)   │     │  Blockchain │
└─────────────┘     └──────────────┘     └─────────────┘
                            │
                            ▼
                    ┌──────────────┐
                    │ Armazenamento│
                    │  Off-Chain   │
                    │ (IPFS/Local) │
                    └──────────────┘
```

### Fluxo de Dados

1. **Sensores IoT** → Coleta de dados (temperatura, umidade, etc.)
2. **Gateway** → Processa e gera hash SHA-256
3. **Blockchain** → Armazena hash + timestamp (imutável)
4. **Off-Chain** → Armazena dados completos (privado, barato)
5. **Verificação** → Qualquer um pode auditar recomputando o hash

## ✅ Status da Configuração

- ✅ Rust 1.90.0
- ✅ Solana CLI 3.0.7
- ✅ Node.js v22.20.0
- ✅ @solana/web3.js
- ✅ Wallet Devnet criada
- 🔄 Anchor CLI (instalando...)

## 🚀 Início Rápido

### 1. Verificar Saldo da Wallet

```bash
source ~/.cargo/env
solana balance
```

Se o saldo for zero, obtenha SOL de teste:

```bash
# Opção 1: Via CLI (pode ter rate limit)
solana airdrop 1

# Opção 2: Via faucet web (recomendado)
# https://faucet.solana.com
# Public Key: FL8ZEiKjEFAWmTLH9iJvMB7ZHrhy5GbWMs6oJAM6fVj6
```

### 2. Testar Cliente JavaScript

```bash
npm install
node client.js
```

O script demonstra:

- Conexão com Solana Devnet
- Verificação de saldo
- Geração de hash de dados de sensor
- Conceito de integridade de dados

### 3. Testar Gateway IoT (Python)

```bash
# Instalar dependências (opcional)
# pip install solders solana base58

./iot_gateway.py
```

O script demonstra:

- Simulação de leitura de sensor
- Geração de hash SHA-256
- Detecção de alterações maliciosas
- Salvamento de dados off-chain

## 📁 Estrutura do Projeto

```
solanHacka/
├── README.md                 # Este arquivo
├── SOLANA_SETUP.md          # Documentação detalhada da configuração
├── package.json             # Dependências Node.js
├── client.js                # Cliente Solana em JavaScript
├── iot_gateway.py           # Gateway IoT em Python
├── index.js                 # Arquivo principal (a ser desenvolvido)
└── programs/                # Smart contracts (próximo passo)
    └── sensor-data/
        └── src/
            └── lib.rs       # Programa Rust/Anchor
```

## 🔑 Informações da Wallet

- **Public Key**: `FL8ZEiKjEFAWmTLH9iJvMB7ZHrhy5GbWMs6oJAM6fVj6`
- **Rede**: Devnet (https://api.devnet.solana.com)
- **Keypair Path**: `~/.config/solana/id.json`

⚠️ **ATENÇÃO**: Esta é uma wallet de DESENVOLVIMENTO. Nunca use em produção!

## 📊 Vantagens do Solana para IoT

| Característica  | Solana   | Ethereum | Tradicional |
| --------------- | -------- | -------- | ----------- |
| Custo/tx        | ~$0.0005 | ~$5-50   | Variável    |
| Velocidade      | 400ms    | 15s-5min | Instantâneo |
| TPS             | 50,000+  | ~15      | Ilimitado   |
| Imutabilidade   | ✅       | ✅       | ❌          |
| Descentralizado | ✅       | ✅       | ❌          |

## 🛠️ Próximos Passos

### 1. Aguardar instalação do Anchor CLI

```bash
# Verificar status
ps aux | grep cargo

# Quando terminar, verificar
anchor --version
```

### 2. Criar Programa Solana (Smart Contract)

```bash
# Inicializar projeto Anchor
anchor init sensor-data

# Editar programs/sensor-data/src/lib.rs
# Adicionar lógica de registro de hashes
```

### 3. Deploy na Devnet

```bash
anchor build
anchor deploy
```

### 4. Integração com Sensores Reais

#### Raspberry Pi + DHT22

```python
import Adafruit_DHT

DHT_SENSOR = Adafruit_DHT.DHT22
DHT_PIN = 4

humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)
```

#### ESP32 + MQTT

```cpp
#include <WiFi.h>
#include <PubSubClient.h>

// Publicar dados via MQTT
client.publish("iot/sensor", json_data);
```

### 5. Dashboard Web

- React + Solana Wallet Adapter
- Visualização de dados históricos
- Verificação de integridade
- Gráficos de tendências

## 📚 Recursos e Documentação

- [Solana Docs](https://docs.solana.com/)
- [Anchor Book](https://book.anchor-lang.com/)
- [Solana Cookbook](https://solanacookbook.com/)
- [Solana Explorer Devnet](https://explorer.solana.com/?cluster=devnet)
- [Faucet Solana](https://faucet.solana.com/)

## 💡 Conceitos-Chave

### On-Chain vs Off-Chain

**On-Chain (Blockchain Solana):**

- Hash SHA-256 dos dados
- Timestamp da leitura
- ID do sensor
- Endereço da wallet

**Off-Chain (IPFS/Database):**

- Dados brutos completos
- Metadados adicionais
- Histórico detalhado
- Logs de diagnóstico

### Verificação de Integridade

```javascript
// 1. Obter hash da blockchain
const onChainHash = "abc123...";

// 2. Obter dados do armazenamento off-chain
const offChainData = fetchData();

// 3. Recomputar hash
const computedHash = sha256(offChainData);

// 4. Verificar
if (computedHash === onChainHash) {
  console.log("✅ Dados íntegros!");
} else {
  console.log("❌ ALERTA: Dados foram alterados!");
}
```

## 🔧 Troubleshooting

### Comando solana não encontrado

```bash
source ~/.cargo/env
# ou adicione ao ~/.zshrc
echo 'source "$HOME/.cargo/env"' >> ~/.zshrc
```

### Airdrop falha

- Use o faucet web: https://faucet.solana.com
- Aguarde alguns minutos (rate limit)

### Anchor não instala

```bash
# Atualizar Rust
rustup update
# Limpar cache
cargo clean
```

## 📈 Casos de Uso Reais

1. **Cadeia de Frio**: Monitoramento de temperatura de vacinas/alimentos
2. **Agricultura**: Sensores de umidade do solo, pH, temperatura
3. **Indústria**: Monitoramento de máquinas, vibração, temperatura
4. **Cidades Inteligentes**: Qualidade do ar, ruído, tráfego
5. **Supply Chain**: Rastreamento de condições de transporte

## 🤝 Contribuindo

Este é um projeto de demonstração educacional. Sinta-se livre para:

- Fazer fork e modificar
- Adicionar novos sensores
- Melhorar a interface
- Sugerir melhorias

## 📄 Licença

MIT License - Use como quiser!

## 🙋 Suporte

Para dúvidas ou problemas:

1. Verifique `SOLANA_SETUP.md` para configuração detalhada
2. Consulte a documentação oficial do Solana
3. Teste os scripts de exemplo fornecidos

---

**Desenvolvido com ❤️ usando Solana Blockchain**
