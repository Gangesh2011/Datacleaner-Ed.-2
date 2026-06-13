# Radhe Krishna
from exception import raise_path_not_found_error
from record_history import logger
from exception import raise_undefined_key_error, validate_dict_schema, invalid_rule_dict_format_error, unsupported_file_format_error, raise_dataframe_required_error
from config import operation_safety_matched_thresholds
from pathlib import Path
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

## matched_thresholds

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
    matched_thresholds_message = []
    matched_thresholds = [] 
    
    for key, value in rules.items():
        if isinstance(value, int) and operation_pct >= value:
            matched_thresholds.append((key, value))
        else:
            matched_thresholds_message.append((key, value))    
    
    if len(matched_thresholds) == 0: return True, None                # Operation is safe.
    matched_thresholds = max(matched_thresholds, key= lambda x: x[1])
    matched_thresholds_message = (item[1] for item in matched_thresholds_message if item[0].endswith(f'.{matched_thresholds[0]}'))
    
    try:
        return False, next(matched_thresholds_message)    # Operation is unsafe 
    except StopIteration:
        invalid_rule_dict_format_error()

def check_dict_matched_thresholds(stat: dict) -> dict:
    """HELPER FUNCTION:  This functiom will check for the matched_thresholds given in stat, 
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
        extracted_safety_matched_thresholds = operation_safety_matched_thresholds[stat['operation']]
        return extracted_safety_matched_thresholds
    except KeyError:
        raise_undefined_key_error(
            given_key=stat['operation'],
            defined_keys=operation_safety_matched_thresholds.keys(),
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
    rule_dict = check_dict_matched_thresholds(stat=stat)
    pct_rows_affected = get_operation_percentage(cell_count=stat['cell_count'], cells_changed=stat['cells_changed'])
    save_operation, operation_risk_message = determine_operation_risk(rules=rule_dict, operation_pct=pct_rows_affected)

    if not save_operation:
        logger.warning(operation_risk_message)

def validate_filesource_info(file_source: pd.DataFrame | str, save_path: str) -> tuple[pd.DataFrame | pd.Series, str]:
    
    if not isinstance(save_path, str) or (isinstance(save_path, str) and Path(save_path).suffix != '.csv'): # save_path is invalid
        unsupported_file_format_error(file_path=save_path)    

    if isinstance(file_source, pd.Series):
        raise_dataframe_required_error()
        
    if isinstance(file_source, pd.DataFrame):
        return file_source, save_path 

    if not isinstance(file_source, str) or (isinstance(file_source, str) and Path(file_source).suffix != '.csv'): # file source is invalid
        unsupported_file_format_error(file_path=file_source)    

    if not Path(file_source).exists():
        raise_path_not_found_error(file_path=file_source) 
    
    return pd.read_csv(file_source), save_path

def extract_copy_name(copy_name: str, save_path: str) -> str:
    """
     Helper Function, The task of this function is to extract copy from file class save df. 
    by default it will create a copy with "_copy" added to the original name
    save_path is supposed to have .csv extension as we validate in validate_filesource_info function
    """
    if copy_name:
        return copy_name
    else:
        base_name = Path(save_path).stem
        return f"{base_name}_copy.csv"

class SaveFile():
    def __init__(self, file_source: pd.DataFrame | str, save_path: str, copy_name: str = None):
        self.df, self.save_path = validate_filesource_info(file_source, save_path) 
        self.copy_name = extract_copy_name(copy_name, save_path)
        

if __name__ == '__main__':
    print('radhe Krishna')
    logger.debug('Radhe Krishna')
    