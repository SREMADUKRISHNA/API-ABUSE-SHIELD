import re

class Normalizer:
    """
    VSMK Normalizer: Standardizes API paths for analysis.
    Converts /products/123 -> /products/{id}
    """
    
    @staticmethod
    def normalize_path(path: str) -> str:
        # Replace numeric IDs
        path = re.sub(r'/\d+', '/{id}', path)
        # Replace UUIDs
        path = re.sub(r'/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', '/{uuid}', path)
        return path

    @staticmethod
    def categorize_method(method: str) -> str:
        if method in ["GET", "HEAD", "OPTIONS"]:
            return "READ"
        elif method in ["POST", "PUT", "PATCH", "DELETE"]:
            return "WRITE"
        return "OTHER"
