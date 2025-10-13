PIVOTS = {
    # Categorical Attributes
    "OnHypertensionMedication": lambda r: r.attrs["OnHypertensionMedication"] == True,
    "HasDiabetes": lambda r: r.attrs["HasDiabetes"] == True,
    "IsSmoker": lambda r: r.attrs["IsSmoker"] == True,
    "IsAfricanAmerican": lambda r: r.attrs["IsAfricanAmerican"] == True,

    # Numerical Attributes
    "Age_<=_avg": lambda r: r.attrs["Age"] <= 65.10,  
    "Systolic_BP_<=_avg": lambda r: r.attrs["Systolic Blood Pressure"] <= 155.80,  
    "Total_Chol_<=_avg": lambda r: r.attrs["Total Cholesterol"] <= 177.30,  
    "HDL_Chol_<=_avg": lambda r: r.attrs["HDL cholesterol"] <= 58.40, 
}