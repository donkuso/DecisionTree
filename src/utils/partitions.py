from config.pivots import PIVOTS

def make_partition(records, lam):
    """
    Inputs: record objects
            lam that returns true or false
    Outputs: a tuple of two lists 
    """
    true_list = []
    false_list = []
    
    for record in records:
        if lam(record):
            true_list.append(record)
        else:
            false_list.append(record)
    return (true_list, false_list)

def find_best_partition(records, strategy):
    """
    Tests all PIVOTS and prints which attribute produces the lowest impurity
    """
    best_pivot = None
    best_score = float('inf')

    for attr, pivot_fn in PIVOTS.items():
        partitions = make_partition(records, pivot_fn)
        score = strategy.calculate(partitions)

        print(f"{attr}: impurity = {score:.4f}")

        if score < best_score:
            best_score = score
            best_pivot = attr
    print(f"\n Best attribute to split on: {best_pivot} (impurity = {best_score:.4f})")
    return best_pivot, best_score