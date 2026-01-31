# API Documentation - Event Planning Simulator

## Overview

Dokumentasi ini menjelaskan struktur API yang dapat digunakan untuk integrasi eksternal dengan Event Planning Simulator di masa depan.

---

## Endpoints (Planned)

### 1. Calculate Simulation

**Endpoint:** `/api/v1/simulate`  
**Method:** `POST`  
**Auth:** API Key required

**Request Body:**
```json
{
  "event_profile": {
    "scale": "Sedang",
    "risk": "Sedang"
  },
  "budget": {
    "initial": 50000000,
    "contingency": 10000000,
    "preparation_months": 6
  },
  "event_params": {
    "type": "Seminar",
    "format": "Hybrid",
    "attendance": 300,
    "ticket_price": 250000,
    "venue_cost": 20000000,
    "catering_percent": 15,
    "promotion_percent": 10,
    "tax_rate": 21
  },
  "economic_factors": {
    "inflation_rate": 5.0,
    "worst_case_drop": 15,
    "volatility": 5
  }
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "metrics": {
      "revenue": 75000000,
      "total_cost": 65000000,
      "net_profit": 10000000,
      "profit_margin": 15.38,
      "cagr": 24.56,
      "real_profit": 9523810
    },
    "costs": {
      "venue": 20000000,
      "catering": 7500000,
      "promotion": 5000000,
      "tax": 6825000,
      "total_with_inflation": 65000000
    },
    "risk_score": 35,
    "recommendations": [
      "Profit margin moderat (10-20%). Tingkatkan promosi untuk menaikkan attendance.",
      "Format hybrid optimal. Alokasi 50% budget promosi ke channel online."
    ],
    "worst_case": {
      "revenue": 63750000,
      "net_profit": -1250000,
      "profit_margin": -1.92
    }
  },
  "timestamp": "2026-01-30T10:30:00Z"
}
```

---

### 2. Optimize Budget

**Endpoint:** `/api/v1/optimize`  
**Method:** `POST`  
**Auth:** API Key required (Premium only)

**Request Body:**
```json
{
  "total_budget": 60000000,
  "event_type": "Seminar",
  "risk_profile": "Sedang"
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "optimal_allocation": {
      "venue": 35.5,
      "catering": 20.3,
      "promotion": 30.2,
      "contingency": 14.0
    },
    "expected_profit_improvement": 12.5,
    "confidence_score": 85
  }
}
```

---

### 3. Get Historical Data

**Endpoint:** `/api/v1/historical/{event_type}`  
**Method:** `GET`  
**Auth:** API Key required

**Parameters:**
- `event_type`: Seminar | Konser | Corporate Gathering | Wedding Expo
- `year`: 2020-2026 (optional)

**Response:**
```json
{
  "status": "success",
  "data": {
    "event_type": "Seminar",
    "historical_averages": {
      "attendance": 300,
      "revenue_range": "50-100 juta",
      "profit_margin": 10,
      "volatility": 5
    },
    "benchmarks": [
      {
        "year": 2025,
        "avg_attendance": 320,
        "avg_revenue": 75000000,
        "avg_profit_margin": 12
      }
    ]
  }
}
```

---

### 4. Export Report

**Endpoint:** `/api/v1/export`  
**Method:** `POST`  
**Auth:** API Key required (Premium only)

**Request Body:**
```json
{
  "simulation_id": "sim_123456",
  "format": "pdf",
  "include_charts": true
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "download_url": "https://api.eventplanning.com/reports/sim_123456.pdf",
    "expires_at": "2026-01-31T10:30:00Z"
  }
}
```

---

## Authentication

### API Key

Semua requests memerlukan API key di header:

```
Authorization: Bearer YOUR_API_KEY
```

**Mendapatkan API Key:**
1. Login ke dashboard
2. Navigate ke Settings > API Keys
3. Generate new API key
4. Copy dan simpan dengan aman

---

## Rate Limiting

- **Free Tier:** 100 requests/day
- **Premium:** 1000 requests/day
- **Enterprise:** Unlimited

**Response Headers:**
```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 995
X-RateLimit-Reset: 1706598600
```

---

## Webhooks (Future)

### Event Types

1. `simulation.completed` - Simulasi selesai
2. `optimization.completed` - Optimasi selesai
3. `report.generated` - Report PDF siap

**Webhook Payload:**
```json
{
  "event": "simulation.completed",
  "data": {
    "simulation_id": "sim_123456",
    "user_id": "user_789",
    "status": "success",
    "created_at": "2026-01-30T10:30:00Z"
  }
}
```

---

## Error Codes

| Code | Message | Description |
|------|---------|-------------|
| 400 | Bad Request | Invalid input parameters |
| 401 | Unauthorized | Missing or invalid API key |
| 403 | Forbidden | Premium feature, upgrade required |
| 404 | Not Found | Resource not found |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Server error |

**Error Response:**
```json
{
  "status": "error",
  "error": {
    "code": 400,
    "message": "Invalid event type",
    "details": "Event type must be one of: Seminar, Konser, Corporate Gathering, Wedding Expo"
  }
}
```

---

## Integration Examples

### Python

```python
import requests

API_KEY = "your_api_key_here"
BASE_URL = "https://api.eventplanning.com/v1"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Simulate event
payload = {
    "event_profile": {"scale": "Sedang", "risk": "Sedang"},
    "budget": {"initial": 50000000, "contingency": 10000000, "preparation_months": 6},
    "event_params": {
        "type": "Seminar",
        "format": "Hybrid",
        "attendance": 300,
        "ticket_price": 250000
    }
}

response = requests.post(f"{BASE_URL}/simulate", json=payload, headers=headers)
result = response.json()

print(f"Profit: Rp {result['data']['metrics']['net_profit']:,}")
print(f"Risk Score: {result['data']['risk_score']}/100")
```

### JavaScript

```javascript
const API_KEY = 'your_api_key_here';
const BASE_URL = 'https://api.eventplanning.com/v1';

async function simulateEvent() {
  const response = await fetch(`${BASE_URL}/simulate`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${API_KEY}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      event_profile: { scale: 'Sedang', risk: 'Sedang' },
      budget: { initial: 50000000, contingency: 10000000, preparation_months: 6 },
      event_params: {
        type: 'Seminar',
        format: 'Hybrid',
        attendance: 300,
        ticket_price: 250000
      }
    })
  });
  
  const result = await response.json();
  console.log('Profit:', result.data.metrics.net_profit);
  console.log('Risk Score:', result.data.risk_score);
}
```

---

## Data Sources Integration

### Kemenparekraf API (Planned)

**Endpoint:** `https://api.kemenparekraf.go.id/v1/events/statistics`

**Usage:**
```python
# Fetch real attendance data
response = requests.get(
    "https://api.kemenparekraf.go.id/v1/events/statistics",
    params={"type": "seminar", "year": 2025}
)
data = response.json()
avg_attendance = data['average_attendance']
```

### BPS Inflasi API (Planned)

**Endpoint:** `https://api.bps.go.id/v1/inflation`

**Usage:**
```python
# Get current inflation rate
response = requests.get("https://api.bps.go.id/v1/inflation/current")
data = response.json()
current_inflation = data['rate']
```

---

## SDKs (Future)

### Official SDKs

- **Python SDK:** `pip install eventplanning-sdk`
- **JavaScript SDK:** `npm install eventplanning-sdk`
- **PHP SDK:** `composer require eventplanning/sdk`

**Example (Python SDK):**
```python
from eventplanning import EventPlanningClient

client = EventPlanningClient(api_key="your_api_key")

simulation = client.simulate(
    event_type="Seminar",
    format="Hybrid",
    attendance=300,
    ticket_price=250000
)

print(simulation.metrics.profit_margin)
print(simulation.recommendations)
```

---

## Support

Untuk pertanyaan API atau integrasi:

📧 **aryhharyanto@proton.me**  
📚 **Documentation:** https://docs.eventplanning.com  
💬 **Discord:** Coming soon

---

**Last Updated:** Januari 2026  
**API Version:** 1.0.0 (Planned)
