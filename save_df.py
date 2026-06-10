# Radhe Krishna
from exception import raise_path_not_found_error
from record_history import logger
from exception import raise_undefined_key_error, validate_dict_schema, invalid_rule_dict_format_error, unsupported_file_format_error
from config import operation_safety_parameter
import os
import pandas as pd

def get_operation_percentage(cell_count: int, cells_changed: int):
    if cell_count == 0:         # Data frame is empty
        logger.warning('Empty Dataframe Given, 0 Pct is returned.')
        return 0

    return int(cells_changed / cell_count * 100)
def determine_operation_risk(rules: dict, operation_pct: int) -> tuple[bool, str | None]:
    """ 
Determine whether an operation exceeds any configured risk threshold.

The function compares `operation_pct` against all threshold values
defined in `rules`. If one or more thresholds are exceeded, the highest
matching threshold is selected and its associated message is returned.

Expected rule format:

{
"warning": 10,
"copy": 20,
"block": 40,
"Operation_Message.warning": "...",
"Operation_Message.copy": "...",
"Operation_Message.block": "..."
}

Naming convention:

* Threshold keys must contain an integer value.
* Message keys must begin with the same prefix as their associated threshold.
* For example:
  "warn_at"      -> "warn_message"
  "copy_at"      -> "copy_message"
  "block_at"     -> "block_message"

## Parameters

rules : dict
Dictionary containing risk thresholds and their associated messages.

operation_pct : int
Calculated operation percentage used to determine risk level.

## Returns

tuple[bool, str | None]

```
(True, None)
    No threshold was exceeded. Operation is considered safe.

(False, message)
    A threshold was exceeded. Returns the message associated
    with the highest matching threshold.
```

## Raises

ValueError
If the rule configuration does not follow the expected format
or if a threshold has no associated message.
"""
    associated_parameter_msg = []
    parameter = [] 
    
    for key, value in rules.items():
        if isinstance(value, int) and operation_pct >= value:
            parameter.append((key, value))
        else:
            associated_parameter_msg.append((key, value))    
    
    if len(parameter) == 0: return True, None
    parameter = max(parameter, key= lambda x: x[1])
    associated_parameter_msg = (item[1] for item in associated_parameter_msg if item[0].endswith(f'.{parameter[0]}'))
    
    try:
        return False, next(associated_parameter_msg)
    except StopIteration:
        invalid_rule_dict_format_error()

def check_dict_parameters(stat: dict) -> dict:
    """HELPER FUNCTION:  This functiom will check for the parameters given in stat, 
    and return rules by which I will define whether operaion is risky or not"""
    
    expected_dict = {
        'operation': str,
        'row_count' : int,
        'cell_count' : int,
        'cells_changed' : int,
        'rows_affected' : int
    }
    validate_dict_schema(dic=stat, expected_dic=expected_dict)
    try:
        extracted_safety_parameters = operation_safety_parameter[stat['operation']]
        return extracted_safety_parameters
    except KeyError:
        raise_undefined_key_error(
            given_key=stat['operation'],
            defined_keys=operation_safety_parameter.keys(),
            key_name="operation",
        )
        

def save_to_df(file_path: str, stat: dict) -> None:
    """
===== Required Stat fomat  ====
(i) -- operation: Clearn built_in operation name. Valid operation names are ['drop_operation', 'fillna', 'fill_outlier']
(ii) --  row_count : total number of rows in dataframe (integer)
(iii) --  cell_count : total number of cells in dataframe (integer)
(iv) --  cells_changed: how many cells changed? (integer)
(v) --   rows_affected: How mant rows are affected?? (integer)
    """
    rule_dict = check_dict_parameters(stat=stat)

def validate_filesource_info(file_source: pd.DataFrame | str, save_path: str) -> tuple[pd.DataFrame | pd.Series, str]:
    
    if not isinstance(save_path, str) or not save_path.endswith('.csv'): # save_path is invalid
        unsupported_file_format_error(file_path=save_path)    

    if isinstance(file_source, pd.DataFrame) or isinstance(file_source, pd.Series):
        return file_source, save_path 
    
    if not isinstance(file_source, str) or not file_source.endswith('.csv'):  # file source is invalid
        unsupported_file_format_error(file_path=file_source)    

    if not os.path.exists(file_source):
        raise_path_not_found_error(file_path=file_source) 
    
    return pd.read_csv(file_source), save_path

class SaveFile():
    def __init__(self, file_source: pd.DataFrame | str, save_path: str, copy_name: str = ''):
        pass       

if __name__ == '__main__':
    logger.debug('Radhe Krishna')
    print("Radhe Krishna")
    print('Radhe Krishna')


    stat = {
        'operation': 'drop_operation',
        'row_count' : 100,
        'cell_count' : 1000,
        'cells_changed' : 50,
        
    }
   