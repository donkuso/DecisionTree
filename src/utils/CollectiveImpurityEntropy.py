from src.utils.parent_strategy import ParentStategy
import math

class CollectiveImpurityEntropy(ParentStategy):
    def impurity(self, records):
        '''
        Calculates entropy for a single partition of records
        '''
        if len(records)== 0:
            return 0
        
        labels = ["Low Risk", "High Risk"]
        entropy = 0
        for label in labels:
            p = self.probability(records, label)
            if p > 0:
                entropy -= p * math.log2(p)
            
        return entropy