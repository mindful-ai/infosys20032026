def check(status):
    match status:
            case 200:
                return "OK"
            case 404:
                return "Not Found"
            case 500:
                return "Server Error"
            case _: # The wildcard or default case
                return "Unknown Status"