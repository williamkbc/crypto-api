import pytest
from app import app

@pytest.fixture
def client():
    """Cria cliente de teste"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_returns_200(client):
    """Testa se /health retorna status 200"""
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'

def test_home_returns_app_info(client):
    """Testa se / retorna informações da API"""
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data['app'] == 'Crypto API'
    assert 'endpoints' in data

def test_prices_returns_bitcoin(client):
    """Testa se /prices retorna preço do Bitcoin"""
    response = client.get('/prices')
    assert response.status_code == 200
    data = response.get_json()
    assert 'bitcoin' in data
    assert 'usd' in data['bitcoin']

def test_prices_filter_works(client):
    """Testa se filtro de criptos funciona"""
    response = client.get('/prices?ids=ethereum,solana')
    assert response.status_code == 200
    data = response.get_json()
    assert 'ethereum' in data
    assert 'solana' in data

def test_portfolio_starts_empty(client):
    """Testa se portfolio começa vazio"""
    response = client.get('/portfolio')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)

def test_add_to_portfolio(client):
    """Testa adicionar item ao portfolio"""
    response = client.post('/portfolio',
        json={
            'crypto': 'bitcoin',
            'amount': 0.5,
            'purchase_price': 65000
        })
    assert response.status_code == 201
    data = response.get_json()
    assert data['message'] == 'Added to portfolio'
    assert data['item']['crypto'] == 'bitcoin'
