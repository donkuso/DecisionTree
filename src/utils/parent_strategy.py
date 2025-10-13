from src.utils.Record import Record

class ParentStategy():
    def probability(self, records, label):
        """
        Returns probabiltiy of seeing the label within list of records
        """
        if len(records) == 0:
            return 0
        count = sum(1 for record in records if record.actual_label == label)
        return count / len(records)
    
    def impurity(self, records):
        """
        Placeholder to be implemented by subclasses (Entropy or Gini).
        Calculates impurity for a single list of records.
        """
        raise NotImplementedError("Subclasses must implement impurity()")

    
    def calculate(self, partitions):
        """
        Calculates the weighted impurity across partitions (shared by all subclasses).
        partitions: list of lists of Record objects
        """
        total_records = sum(len(p) for p in partitions)
        if total_records == 0:
            return 0

        weighted_sum = 0
        for partition in partitions:
            weight = len(partition) / total_records
            weighted_sum += weight * self.impurity(partition)

        return weighted_sum