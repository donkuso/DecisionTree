from src.utils.Record import Record 
from src.utils.partitions import make_partition, find_best_partition
from src.utils.parent_strategy import ParentStategy
from src.utils.CollectiveImpurityEntropy import CollectiveImpurityEntropy
from src.utils.CollectiveImpurityGini import CollectiveImpurityGini
from config import configs

def main():
    # Load data
    records = Record.load("/Users/oliviadonkus/Desktop/DS5010/homework/DecisionTrees/data/input/training_data.csv")
    print(f"Loaded {len(records)} records.\n")

    # Calculate averages if config says to
    if configs.FIND_AVERAGES:
        print("=" * 50)
        print("CALCULATING AVERAGES")
        print("=" * 50)
        averages = Record.calculate_averages(records)
        print("=" * 50)
        print()
     
    
    # Find best split if config says to
    if configs.FIND_BEST_SPLIT:
        print("=" * 50)
        print("FINDING BEST PARTITION")
        print("=" * 50)
        
        if configs.CALCULATION_TO_USE == "ENTROPY":
            strategy = CollectiveImpurityEntropy()
            print("Using Information Gain (Entropy)")
        elif configs.CALCULATION_TO_USE == "GINI":
            strategy = CollectiveImpurityGini()
            print("Using Gini Impurity")
        else:
            raise ValueError(f"Unknown calculation method: {configs.CALCULATION_TO_USE}")
        
        best_attr, best_score = find_best_partition(records, strategy)
        print(f"Best partition: {best_attr} - Score: {best_score:.4f}")
        print("=" * 50)
        print()


if __name__ == "__main__":
    main()
    


