def handler_errors(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            print(f'Error: {e}')
        except Exception as e:
            print(f'Unexpected error: {e}')
        finally:
            input('Press Enter to continue...')
        return None
    return wrapper