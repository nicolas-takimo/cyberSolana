# 🚀 Próximos Passos - Desenvolvimento do Sistema

## ✅ Configuração Concluída

- ✅ Rust 1.90.0
- ✅ Solana CLI 3.0.7
- ✅ Anchor CLI 0.32.1
- ✅ Node.js v22.20.0
- ✅ @solana/web3.js instalado
- ✅ Wallet Devnet criada
- ✅ Scripts de demonstração funcionando

## 📝 Tarefas Imediatas

### 1. Obter SOL de Teste (PRIORIDADE)

Sua wallet precisa de SOL para transações:

```bash
# Public Key: FL8ZEiKjEFAWmTLH9iJvMB7ZHrhy5GbWMs6oJAM6fVj6

# Opção 1: Faucet Web (RECOMENDADO)
# Acesse: https://faucet.solana.com
# Cole o public key acima e clique em "Request Airdrop"

# Opção 2: Via CLI (pode ter rate limit)
source ~/.cargo/env
solana airdrop 1

# Verificar saldo
solana balance
```

### 2. Criar Programa Solana com Anchor

```bash
cd ~/Documentos/solanHacka
anchor init sensor-registry

cd sensor-registry
```

Edite `programs/sensor-registry/src/lib.rs`:

```rust
use anchor_lang::prelude::*;

declare_id!("Fg6PaFpoGXkYsidMpWTK6W2BeZ7FEfcYkg476zPFsLnS");

#[program]
pub mod sensor_registry {
    use super::*;

    pub fn register_sensor_data(
        ctx: Context<RegisterData>,
        sensor_id: String,
        data_hash: [u8; 32],
        timestamp: i64,
    ) -> Result<()> {
        let data_record = &mut ctx.accounts.data_record;
        data_record.sensor_id = sensor_id;
        data_record.data_hash = data_hash;
        data_record.timestamp = timestamp;
        data_record.authority = ctx.accounts.authority.key();
        Ok(())
    }
}

#[derive(Accounts)]
pub struct RegisterData<'info> {
    #[account(
        init,
        payer = authority,
        space = 8 + 32 + 32 + 8 + 32
    )]
    pub data_record: Account<'info, SensorDataRecord>,
    #[account(mut)]
    pub authority: Signer<'info>,
    pub system_program: Program<'info, System>,
}

#[account]
pub struct SensorDataRecord {
    pub sensor_id: String,
    pub data_hash: [u8; 32],
    pub timestamp: i64,
    pub authority: Pubkey,
}
```

### 3. Build e Deploy

```bash
# Build do programa
anchor build

# Obter o Program ID
solana address -k target/deploy/sensor_registry-keypair.json

# Atualizar o Program ID em lib.rs e Anchor.toml

# Deploy na devnet
anchor deploy

# Testar
anchor test
```

### 4. Atualizar Cliente JavaScript

Edite `client.js` para interagir com o programa:

```javascript
const anchor = require("@coral-xyz/anchor");
const { SystemProgram } = require("@solana/web3.js");

// ... código existente ...

async function registerDataOnChain(sensorData) {
  const provider = anchor.AnchorProvider.local();
  anchor.setProvider(provider);

  // Carregar IDL do programa
  const idl = JSON.parse(
    fs.readFileSync("./target/idl/sensor_registry.json", "utf8")
  );

  const programId = new PublicKey("SEU_PROGRAM_ID_AQUI");
  const program = new anchor.Program(idl, programId, provider);

  // Gerar hash
  const dataHash = hashSensorData(sensorData);
  const hashBuffer = Buffer.from(dataHash, "hex");

  // Criar conta para armazenar dados
  const dataRecord = anchor.web3.Keypair.generate();

  // Enviar transação
  const tx = await program.methods
    .registerSensorData(
      sensorData.sensorId,
      Array.from(hashBuffer),
      new anchor.BN(sensorData.timestamp)
    )
    .accounts({
      dataRecord: dataRecord.publicKey,
      authority: provider.wallet.publicKey,
      systemProgram: SystemProgram.programId,
    })
    .signers([dataRecord])
    .rpc();

  console.log("✅ Dados registrados on-chain!");
  console.log("📝 Transação:", tx);
  console.log(
    "🔗 Explorer:",
    `https://explorer.solana.com/tx/${tx}?cluster=devnet`
  );
}
```

### 5. Criar Interface Web (Opcional)

```bash
# Criar app React
npx create-react-app sensor-dashboard
cd sensor-dashboard

# Instalar dependências Solana
npm install @solana/web3.js @solana/wallet-adapter-react \
  @solana/wallet-adapter-react-ui @solana/wallet-adapter-wallets \
  @coral-xyz/anchor

# Desenvolver dashboard...
```

### 6. Integração com Sensores Reais

#### Raspberry Pi

```bash
# Instalar bibliotecas
pip3 install Adafruit_DHT RPi.GPIO

# Conectar sensor DHT22 ao GPIO 4
# VCC -> 3.3V
# GND -> GND
# DATA -> GPIO 4
```

#### ESP32 + WiFi

```cpp
#include <WiFi.h>
#include <HTTPClient.h>
#include <DHT.h>

#define DHTPIN 4
#define DHTTYPE DHT22

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(115200);
  WiFi.begin("SSID", "PASSWORD");
  dht.begin();
}

void loop() {
  float temp = dht.readTemperature();
  float hum = dht.readHumidity();

  // Enviar para gateway que comunica com Solana
  sendToGateway(temp, hum);

  delay(60000); // 1 minuto
}
```

## 📊 Estrutura Final Esperada

```
solanHacka/
├── README.md
├── SOLANA_SETUP.md
├── NEXT_STEPS.md (este arquivo)
├── package.json
├── client.js (atualizado com Anchor)
├── iot_gateway.py
├── check-env.sh
├── sensor-registry/ (Anchor project)
│   ├── Anchor.toml
│   ├── Cargo.toml
│   ├── programs/
│   │   └── sensor-registry/
│   │       └── src/
│   │           └── lib.rs
│   ├── tests/
│   ├── target/
│   │   ├── deploy/
│   │   └── idl/
│   └── migrations/
└── sensor-dashboard/ (React app - opcional)
    ├── src/
    ├── public/
    └── package.json
```

## 🎯 Roadmap Completo

### Fase 1: Fundação ✅ (CONCLUÍDO)

- [x] Configurar ambiente Solana
- [x] Instalar ferramentas
- [x] Criar scripts de demonstração
- [x] Testar conectividade

### Fase 2: Smart Contract (Próximo)

- [ ] Criar programa Anchor
- [ ] Implementar lógica de registro
- [ ] Adicionar verificação de hash
- [ ] Escrever testes
- [ ] Deploy na devnet

### Fase 3: Integração Cliente

- [ ] Atualizar cliente JavaScript
- [ ] Implementar envio de transações
- [ ] Adicionar error handling
- [ ] Criar CLI tool

### Fase 4: Hardware IoT

- [ ] Configurar Raspberry Pi
- [ ] Conectar sensor DHT22
- [ ] Implementar coleta automática
- [ ] Setup MQTT broker (opcional)

### Fase 5: Dashboard Web

- [ ] Criar interface React
- [ ] Integrar Wallet Adapter
- [ ] Visualizar dados históricos
- [ ] Gráficos e analytics

### Fase 6: Produção

- [ ] Testes em devnet
- [ ] Security audit
- [ ] Deploy na mainnet
- [ ] Documentação final

## 🔗 Links Úteis

- [Anchor Tutorial](https://book.anchor-lang.com/anchor_in_depth/intro.html)
- [Solana Program Examples](https://github.com/solana-developers/program-examples)
- [Building on Solana](https://solana.com/developers/guides)
- [Anchor GitHub](https://github.com/coral-xyz/anchor)

## 💡 Dicas

1. **Sempre teste na devnet primeiro!**
2. **Faça backup da seed phrase**
3. **Use .gitignore para keypairs**
4. **Monitore custos de transação**
5. **Implemente retry logic para rate limits**

## 🐛 Troubleshooting

### Erro: Program ID mismatch

```bash
anchor keys sync
anchor build
```

### Erro: Insufficient funds

```bash
solana airdrop 2
```

### Erro: Transaction simulation failed

- Verifique se há SOL suficiente
- Confirme que o programa foi deployed
- Valide os dados de entrada

## 📞 Precisa de Ajuda?

1. Revisar documentação em `SOLANA_SETUP.md`
2. Executar `./check-env.sh` para diagnóstico
3. Consultar logs: `solana logs`
4. Anchor Discord: https://discord.gg/anchor

---

**Pronto para começar? Execute: `anchor init sensor-registry`**
