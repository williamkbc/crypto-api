from flask import Flask, jsonify, request
import os
from datetime import datetime

app = Flask(__name__)

# Simular dados (em produção seria PostgreSQL)
portfolio = []

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "environment": os.getenv("ENVIRONMENT", "development")
    })

@app.route('/')
def home():
    return jsonify({
        "app": "Crypto API",
        "version": "1.0.0",
        "endpoints": ["/health", "/prices", "/portfolio"]
    })

@app.route('/prices')
def get_prices():
    """Retorna preços simulados de criptomoedas."""
    cryptos = request.args.get('ids', 'bitcoin,ethereum,solana').split(',')
    
    mock_prices = {
        "bitcoin": {"usd": 67500.00, "brl": 337500.00},
        "ethereum": {"usd": 3450.00, "brl": 17250.00},
        "solana": {"usd": 145.00, "brl": 725.00},
        "cardano": {"usd": 0.45, "brl": 2.25},
        "polkadot": {"usd": 7.20, "brl": 36.00}
    }
    
    result = {}
    for crypto in cryptos:
        crypto = crypto.strip().lower()
        if crypto in mock_prices:
            result[crypto] = mock_prices[crypto]
    
    return jsonify(result)

@app.route('/portfolio', methods=['GET'])
def list_portfolio():
    return jsonify(portfolio)

@app.route('/portfolio', methods=['POST'])
def add_to_portfolio():
    data = request.json
    item = {
        "id": len(portfolio) + 1,
        "crypto": data.get("crypto"),
        "amount": data.get("amount"),
        "purchase_price": data.get("purchase_price"),
        "added_at": datetime.now().isoformat()
    }
    portfolio.append(item)
    return jsonify({"message": "Added to portfolio", "item": item}), 201

if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
