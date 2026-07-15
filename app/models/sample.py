from dataclasses import dataclass


@dataclass
class Sample:
    sample_id: str
    name: str
    average_production_minutes: int
    yield_rate: float
    stock_quantity: int


class SampleRepository:
    def __init__(self):
        self._samples = []

    def add(self, sample: Sample) -> None:
        self._samples.append(sample)

    def all(self) -> list:
        return list(self._samples)

    def find_by_id(self, sample_id: str) -> Sample | None:
        for sample in self._samples:
            if sample.sample_id == sample_id:
                return sample
        return None

    def search_by_name(self, keyword: str) -> list:
        lowered = keyword.lower()
        return [sample for sample in self._samples if lowered in sample.name.lower()]

    def exists(self, sample_id: str) -> bool:
        return self.find_by_id(sample_id) is not None

    def next_sample_id(self) -> str:
        return f"S-{len(self._samples) + 1:03d}"

    def decrease_stock(self, sample_id: str, quantity: int) -> bool:
        sample = self.find_by_id(sample_id)
        if sample is None or sample.stock_quantity < quantity:
            return False
        sample.stock_quantity -= quantity
        return True
