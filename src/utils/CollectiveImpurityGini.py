from src.utils.parent_strategy import ParentStategy

class CollectiveImpurityGini(ParentStategy):
    def impurity(self, records):
        '''
        Calculates Gini impurity for a single partition of records
        '''
        if len(records)== 0:
            return 0
        
        labels = ["Low Risk", "High Risk"]
        gini = 1
        for label in labels:
            p = self.probability(records, label)
            gini -= p ** 2
            
        return gini