import csv

class Record:
    def __init__(self, input_values, actual_label):
      self.attrs = input_values 
      self.actual_label = actual_label
      self.predicted_label = None
   
    def str_to_bool(value):
       if isinstance(value, bool):
          return value
       value = value.strip().lower()
       if value in ("true", "yes", "1"):
          return True
       elif value in ("false", "no", "0"):
          return False
       else:
          return False
    
    @staticmethod
    def load(filename):
        """
        Reads data from csv
        Returns list of Record objects
        """
        records = []
        record_id = 1
        
        with open(filename, newline='', encoding='utf-8-sig') as csvfile:
          reader = csv.DictReader(csvfile)
          for row in reader:
             row = {k.strip(): v.strip() for k, v in row.items()}
             input_values = {
                "ID": record_id, 
                "Age": int(row["Age"]),
                "Systolic Blood Pressure": int(row["Systolic Blood Pressure"]),
                "OnHypertensionMedication": Record.str_to_bool(row["OnHypertensionMedication"]),
                "HasDiabetes": Record.str_to_bool(row["HasDiabetes"]),
                "IsSmoker": Record.str_to_bool(row["IsSmoker"]),
                "Total Cholesterol": int(row["Total Cholesterol"]),
                "HDL cholesterol": int(row["HDL cholesterol"]),
                "IsAfricanAmerican": Record.str_to_bool(row["IsAfricanAmerican"]),
                "Gender": row["Gender"].strip().capitalize()
             }
             actual_label = row["Assessment"].strip()  # "Low Risk" or "High Risk"
             record = Record(input_values, actual_label)
             records.append(record)
             record_id += 1

        return records
    def calculate_averages(records):
      numerical_attrs = [
            "Age",
            "Systolic Blood Pressure",
            "Total Cholesterol",
            "HDL cholesterol"
        ]
      averages = {}
        
      for attr in numerical_attrs:
            total = sum(record.attrs[attr] for record in records)
            average = total / len(records)
            averages[attr] = average
            print(f"Average {attr}: {average:.2f}")
        
      return averages