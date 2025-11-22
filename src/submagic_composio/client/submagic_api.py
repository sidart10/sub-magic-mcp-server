import httpx
import logging
from typing import Optional, Dict, Any, Union

logger = logging.getLogger(__name__)

API_BASE_URL = "https://api.submagic.co/v1"

class SubmagicAPIError(Exception):
    """Custom exception for Submagic API errors."""
    def __init__(self, status_code: int, message: str, rate_limit_info: Optional[Dict] = None):
        self.status_code = status_code
        self.message = message
        self.rate_limit_info = rate_limit_info
        super().__init__(f"Submagic API Error {status_code}: {message}")

class SubmagicClient:
    """Async HTTP client for Submagic API."""
    
    def __init__(self, base_url: str = API_BASE_URL, timeout: float = 120.0):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout

    async def request(
        self,
        method: str,
        endpoint: str,
        api_key: str,
        data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Make HTTP request to Submagic API with error handling.
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint path (without base URL)
            api_key: Submagic API Key
            data: Request body data
            params: Query parameters
            
        Returns:
            JSON response data or error dict
            
        Raises:
            SubmagicAPIError: For specific API errors that should interrupt flow? 
            Actually, the standalone version returns error dicts for tools to handle gracefully.
            I will keep that pattern for compatibility: return dict with "error" key or valid data.
            WAIT - Architecture doc says "Translate Submagic API errors to user-friendly messages" in the tool.
            The standalone `make_api_request` catches exceptions and returns dicts.
            I will follow that pattern to minimize change.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        
        headers = {
            "x-api-key": api_key,
            "Content-Type": "application/json"
        }
        
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                response = await client.request(
                    method=method,
                    url=url,
                    json=data,
                    params=params,
                    headers=headers
                )
                
                # Handle rate limiting
                if response.status_code == 429:
                    return {
                        "error": "Rate limit exceeded",
                        "message": "You've hit the rate limit for this operation. Please wait and try again.",
                        "limits": {
                            "lightweight_operations": "1000 requests/hour",
                            "standard_operations": "500 requests/hour",
                            "upload_operations": "500 requests/hour"
                        }
                    }
                
                # Handle authentication errors
                if response.status_code == 401:
                    return {
                        "error": "Authentication failed",
                        "message": "Invalid API key. Check your API key configuration."
                    }
                
                response.raise_for_status()
                return response.json()
                
            except httpx.HTTPStatusError as e:
                error_detail = "Unknown error"
                try:
                    error_data = e.response.json()
                    error_detail = error_data.get("message", error_data.get("error", str(error_data)))
                except:
                    error_detail = e.response.text or str(e)
                
                return {
                    "error": f"API Error ({e.response.status_code})",
                    "message": error_detail,
                    "suggestion": "Check the API documentation at https://docs.submagic.co for more details."
                }
                
            except httpx.TimeoutException:
                return {
                    "error": "Request timeout",
                    "message": "The request took too long to complete. The video might be too large or the server is busy.",
                    "suggestion": "Try with a smaller video or wait a few minutes and retry."
                }
                
            except Exception as e:
                return {
                    "error": "Request failed",
                    "message": str(e),
                    "suggestion": "Check your internet connection and API key configuration."
                }

