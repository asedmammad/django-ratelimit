class Ratelimited(Exception):
    """
    Exception raised when a rate limit is exceeded.
    
    This exception is caught by RatelimitMiddleware and handled by the 
    RATELIMIT_VIEW setting to return appropriate error responses.
    """
    pass
