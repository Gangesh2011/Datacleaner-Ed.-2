"""
Radhe Krishna
I will dump all rules in this files, as it looks ugly as a part of main file
"""
operation_safety_parameter = {
    "drop_operation" : {
        'warning': 10,
        'copy': 20,
        'block': 40,
        "Operation_Message.warning": "{0} Dropping null values will remove more than 10% of the data.",
        "Operation_Message.copy": "{0} Dropping null values will remove more than 20% of the data. A copy is created named as copy.csv, no changes are made on orignal file \nTo conduct the operation set 'risk_operation_safety' = False",
        "Operation_Message.block": "{0} Dropping null values would remove more than 40% of the data. Operation blocked\nTo conduct the operation set 'risk_operation_safety' = False",
     }
}
