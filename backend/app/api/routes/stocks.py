from fastapi import APIRouter

router = APIRouter()

# Planned market-data endpoints:
# GET /stocks/search?query=AAPL
# GET /stocks/{ticker}
# GET /stocks/{ticker}/prices
# GET /stocks/{ticker}/fundamentals
# POST /stocks/{ticker}/refresh
