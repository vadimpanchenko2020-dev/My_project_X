class LogAnalyzer:
    def __init__(self, log: list = None):
        self.log = list(log) if log is not None else []

    def add(self, message: str):
        self.log.append(message)

    def __len__(self) -> int:
        return len(self.log)

    def __str__(self) -> str:
        if not self.log:
            return "Пустой лог"
        return "\n".join(str(item) for item in self.log)    

    def __call__(self) -> list:        
        return self.log

    def __iter__(self) -> str:
        return (i for i in self.log)

    @classmethod
    def from_file(cls, path: str):
        with open(path, encoding="utf-8") as file:
            f = [x.strip() for x in file]
        return cls(f)

    @classmethod
    def from_string(cls, text: str):
        f = text.split("\n")
        return cls(f)