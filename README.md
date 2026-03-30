# Currency Converter Web App

A simple Flask web application for converting currencies using real-time exchange rates.

## Features

- **Real-time Exchange Rates**: Fetches current rates from public APIs
- **Caching System**: Rates are cached for 10 minutes to improve performance
- **Persistent Cache**: Cache is saved to file and persists between app restarts
- **Error Handling**: Comprehensive validation and error messages
- **Clean UI**: Simple, responsive web interface

## Installation

1. Install Python 3.7+
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Development

1. Run the application:
   ```bash
   python app.py
   ```

2. Open your browser and go to `http://127.0.0.1:5000/`

### Production

Set environment variables:
```bash
export FLASK_DEBUG=False
export PORT=8000
python app.py
```

## Environment Variables

- `FLASK_DEBUG`: Set to `True` for development mode (default: `False`)
- `PORT`: Port to run the server on (default: `5000`)

## Web Interface

1. Enter:
   - Amount to convert
   - Base currency (3-letter code like USD)
   - Target currency (3-letter code like EUR)

2. Click "Convert Currency" to see the result

## Supported Currencies

The app supports all major world currencies with 3-letter codes:
- USD (US Dollar)
- EUR (Euro)
- GBP (British Pound)
- JPY (Japanese Yen)
- And many more...

## Deployment

### Local Deployment

```bash
pip install -r requirements.txt
python app.py
```

### Cloud Deployment (Heroku, Railway, etc.)

1. Ensure `requirements.txt` is included
2. Set environment variables in your deployment platform
3. Use a production WSGI server like Gunicorn for better performance

## Technical Details

- **APIs Used**:
  - Primary: open.er-api.com
  - Fallback: api.exchangerate.host
- **Cache Duration**: 10 minutes
- **Cache File**: `exchange_rates_cache.json`
- **Framework**: Flask
- **Libraries**: requests, json, time, os

## API Rate Limits

- Free APIs are used, so there may be rate limits
- Caching helps reduce API calls
- If you exceed limits, wait a few minutes or try again later

## Development

The app runs in debug mode by default. For production, set `debug=False` in `app.run()`.