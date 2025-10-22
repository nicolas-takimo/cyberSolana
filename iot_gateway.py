#!/usr/bin/env python3
"""
Gateway IoT -> Solana
Sistema de registro de dados de sensores na blockchain

Este script demonstra como:
1. Ler dados de sensores (simulado)
2. Gerar hashes criptográficos
3. Preparar dados para envio à blockchain Solana

Requisitos:
    pip install solders solana base58
"""

import hashlib
import json
import time
from datetime import datetime
from typing import Dict, Any

def read_sensor_data() -> Dict[str, Any]:
    """
    Simula leitura de sensor IoT.
    
    Em produção, isso seria substituído por:
    - Leitura de GPIO (Raspberry Pi)
    - Comunicação serial (Arduino/ESP32)
    - APIs de sensores (DHT22, BMP280, etc.)
    
    Returns:
        Dicionário com dados do sensor
    """
    import random
    
    return {
        'sensor_id': 'TEMP_001',
        'timestamp': int(time.time()),
        'readings': {
            'temperature': round(random.uniform(15.0, 35.0), 2),
            'humidity': round(random.uniform(30.0, 80.0), 2),
            'pressure': round(random.uniform(980.0, 1020.0), 2)
        },
        'location': {
            'lat': -23.5505,
            'lon': -46.6333
        },
        'metadata': {
            'device': 'RaspberryPi_4B',
            'firmware': 'v1.0.0'
        }
    }

def generate_hash(data: Dict[str, Any]) -> str:
    """
    Gera hash SHA-256 dos dados do sensor.
    
    Este hash será armazenado on-chain para garantir
    integridade e imutabilidade dos dados.
    
    Args:
        data: Dados do sensor
        
    Returns:
        Hash SHA-256 em hexadecimal
    """
    # Converter para JSON com chaves ordenadas para consistência
    json_str = json.dumps(data, sort_keys=True)
    
    # Gerar hash SHA-256
    hash_object = hashlib.sha256(json_str.encode('utf-8'))
    return hash_object.hexdigest()

def verify_data_integrity(original_data: Dict[str, Any], hash_value: str) -> bool:
    """
    Verifica se os dados não foram alterados comparando hashes.
    
    Args:
        original_data: Dados originais
        hash_value: Hash esperado
        
    Returns:
        True se os dados são íntegros, False caso contrário
    """
    computed_hash = generate_hash(original_data)
    return computed_hash == hash_value

def prepare_transaction_data(sensor_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Prepara dados para envio à blockchain Solana.
    
    Args:
        sensor_data: Dados brutos do sensor
        
    Returns:
        Dados formatados para transação
    """
    data_hash = generate_hash(sensor_data)
    
    return {
        'hash': data_hash,
        'timestamp': sensor_data['timestamp'],
        'sensor_id': sensor_data['sensor_id'],
        'signature': None  # Será preenchido pelo programa Solana
    }

def save_data_offchain(sensor_data: Dict[str, Any], filename: str = None):
    """
    Salva dados completos off-chain (local ou IPFS).
    
    Apenas o hash vai para a blockchain, economizando custos
    e mantendo a privacidade dos dados completos.
    
    Args:
        sensor_data: Dados completos do sensor
        filename: Nome do arquivo (opcional)
    """
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'sensor_data_{timestamp}.json'
    
    with open(filename, 'w') as f:
        json.dump(sensor_data, f, indent=2)
    
    print(f"✅ Dados salvos off-chain: {filename}")
    return filename

def demonstrate_integrity_workflow():
    """
    Demonstra o fluxo completo de garantia de integridade.
    """
    print("\n🔐 === DEMONSTRAÇÃO: FLUXO DE INTEGRIDADE DE DADOS ===\n")
    
    # 1. Leitura de sensor
    print("📡 1. Lendo dados do sensor...")
    sensor_data = read_sensor_data()
    print(f"   Sensor ID: {sensor_data['sensor_id']}")
    print(f"   Temperatura: {sensor_data['readings']['temperature']}°C")
    print(f"   Umidade: {sensor_data['readings']['humidity']}%")
    
    # 2. Gerar hash
    print("\n🔑 2. Gerando hash criptográfico...")
    data_hash = generate_hash(sensor_data)
    print(f"   Hash SHA-256: {data_hash}")
    
    # 3. Salvar dados off-chain
    print("\n💾 3. Salvando dados completos off-chain...")
    filename = save_data_offchain(sensor_data)
    
    # 4. Preparar transação
    print("\n📦 4. Preparando dados para blockchain...")
    tx_data = prepare_transaction_data(sensor_data)
    print(f"   Hash para on-chain: {tx_data['hash']}")
    print(f"   Timestamp: {datetime.fromtimestamp(tx_data['timestamp'])}")
    
    # 5. Simular verificação futura
    print("\n✅ 5. Verificando integridade dos dados...")
    is_valid = verify_data_integrity(sensor_data, data_hash)
    if is_valid:
        print("   ✓ Dados íntegros! Hash corresponde.")
    else:
        print("   ✗ ALERTA: Dados foram alterados!")
    
    # 6. Simular alteração maliciosa
    print("\n⚠️  6. Simulando tentativa de alteração maliciosa...")
    tampered_data = sensor_data.copy()
    tampered_data['readings']['temperature'] = 100.0  # Valor falso
    
    is_tampered_valid = verify_data_integrity(tampered_data, data_hash)
    if not is_tampered_valid:
        print("   ✓ Alteração detectada! Sistema protegido.")
    else:
        print("   ✗ ERRO: Alteração não detectada!")
    
    # 7. Próximos passos
    print("\n🚀 PRÓXIMOS PASSOS:")
    print("1. ✅ Hash gerado e validado")
    print("2. ⏳ Enviar hash para programa Solana (aguardando Anchor)")
    print("3. ⏳ Integrar com sensores IoT reais (DHT22, BMP280, etc.)")
    print("4. ⏳ Configurar armazenamento IPFS para dados off-chain")
    print("5. ⏳ Criar dashboard web para monitoramento")
    
    print("\n💡 CONCEITO-CHAVE:")
    print("- Dados completos: Off-chain (privado, barato)")
    print("- Hash + timestamp: On-chain (público, imutável)")
    print("- Custo: ~0.000005 SOL por registro (~$0.0005)")
    print("- Velocidade: ~400ms de confirmação")

def example_sensor_integration():
    """
    Exemplo de integração com sensor real (DHT22).
    Descomente e adapte conforme seu hardware.
    """
    print("\n📌 EXEMPLO: Integração com DHT22 (Raspberry Pi)")
    print("""
    # Instalar biblioteca
    pip install Adafruit_DHT
    
    # Código de exemplo
    import Adafruit_DHT
    
    DHT_SENSOR = Adafruit_DHT.DHT22
    DHT_PIN = 4  # GPIO 4
    
    humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)
    
    if humidity is not None and temperature is not None:
        sensor_data = {
            'sensor_id': 'DHT22_001',
            'timestamp': int(time.time()),
            'readings': {
                'temperature': temperature,
                'humidity': humidity
            }
        }
        
        # Gerar hash e enviar para Solana
        data_hash = generate_hash(sensor_data)
        # send_to_solana(data_hash, sensor_data['timestamp'])
    """)

if __name__ == '__main__':
    demonstrate_integrity_workflow()
    print("\n" + "="*60)
    example_sensor_integration()
