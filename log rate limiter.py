class Logger:

    def __init__(self):
        self.last_printed = {}

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:

        if message in self.last_printed:
           previous_timestamp=self.last_printed.get(message)
           difference=timestamp-previous_timestamp
           if difference<10:
             return False

        self.last_printed[message]=timestamp
        return True
          