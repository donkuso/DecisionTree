

1. REFLECTION:
This assignment was quite challenging for me, and I struggled throughout most of the implementation. One difficulty I encountered involved debugging and tracing errors through multiple files. I had CSV loading issues due to utf-8 vs utf-8-sig encoding. Additionally, I learned about the importance of having a "@staticmethod" decorator in front of methods that don't use self in a class. 
I also had difficulty understanding how the different components of the decision tree algorithm worked together. The addition of the lambda functions and the PIVOTS dictionary structure was difficult, especially understanding how they would be used dynamically in the partition-finding process. 
Once I fixed the encoding issue and understood the CSV structure, adding the lambdas became straightforward. 
Did the assignment serve its purpose? Yes, despite the struggles, this assignment did serve its purpose. It forced me to understand how decision tree algorithms work. The difficulty level pushed me to engage with the material, which ultimately led to better understanding even if the process was frustrating.

2. CALCULATION: 
Based on the calculation, the "training_data.csv" should be partitioned based on HDL_Cholesterol

3. CITATIONS AND REFERENCES
Citations and References:

AI Assistance:
Claude AI (Anthropic) - Used for debugging CSV loading issues, particularly:
  * Identifying and resolving the BOM (Byte Order Mark) encoding error with utf-8-sig
  * Debugging the @staticmethod decorator issue in the Record class
  * Fixing KeyError issues related to CSV column name mismatches

Online sources:
https://refactoring.guru/design-patterns/strategy
Other:
Course materials, previous weeks in class assignments

