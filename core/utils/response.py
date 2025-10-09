from django.http import JsonResponse

def flatten_serializer_errors(errors):
    formatted = {}
    for key, value in errors.items():
        if isinstance(value, list):
            formatted[key] = ", ".join(str(v) for v in value)
        elif isinstance(value, dict):
            formatted[key] = flatten_serializer_errors(value)
        else:
            formatted[key] = str(value)
    return formatted


class APIResponse:
    """
    Standardized API response generator.
    """

    def __init__(self, status=True, data=None, message="", code=200):
        self.status = status
        self.data = data or []
        self.message = message
        self.code = code

    def to_dict(self):
        return {
            "status": self.status,
            "data": self.data,
            "message": self.message,
            "code": self.code,
        }

    def to_response(self):
        return JsonResponse(self.to_dict(), status=self.code, safe=False)

    # Optional helpers
    @classmethod
    def success(cls, data=None, message="", code=200):
        return cls(True, data, message, code).to_response()

    @classmethod
    def error(cls, message="Something went wrong", code=400, data=None):
        return cls(False, data, message, code).to_response()

    @classmethod
    def validation_error(cls, data=None, message="Validation failed", code=400):
        if isinstance(data, dict):
            data = flatten_serializer_errors(data)
        return cls(False, data, message, code).to_response()