import logging

class DataProcessor:
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def validate_input(self, data):
        if not isinstance(data, dict):
            raise ValueError('Input must be a dictionary')
        if 'id' not in data or not isinstance(data['id'], int):
            raise ValueError('Invalid or missing id field')
        return True

    def process(self, queue):
        while True:
            item = queue.get()
            if item is None:
                break
            
            try:
                self.validate_input(item)
                self._execute(item)
            except (ValueError, TypeError) as e:
                self.logger.error(f'validation error: {e}')
            except Exception as e:
                self.logger.critical(f'processing failure: {e}')

    def _execute(self, data):
        self.logger.info(f'processing item {data.get("id")}')