from record_history import logger
def helper_send_error(dic: dict) -> str:
    """
    Helper function for validate_dict_schema that will  return given dict in a neat format
    """
    msg = ""
    for key, value in dic.items():
        msg += f"{key}: {value}\n"
    return msg

def raise_undefined_key_error(
    given_key: str,
    defined_keys,
    key_name: str = "key",
) -> None:
    """Raise a reusable error when a requested key is not defined."""
    defined_keys = list(defined_keys)
    undefined_key_error = (f'''
    Undefined {key_name} given: {given_key}
    Defined {key_name}s are: {defined_keys}
                        ''')
    logger.error(undefined_key_error)
    raise KeyError(undefined_key_error)

def validate_dict_schema(dic: dict, expected_dic: dict):
    """ """
    if len(dic.keys()) < len(expected_dic.keys()):
        missing_key_error = (f'''
    Some keys are missing, format must be {helper_send_error(dic=expected_dic)}''')
        logger.error(missing_key_error)
        raise KeyError (missing_key_error)
    
    if len(dic.keys()) > len(expected_dic.keys()):
        unexpected_key_error = (f'''
    Unexpected key given, format must be \n
    {helper_send_error(dic=expected_dic)}
                        ''')
        logger.error(unexpected_key_error)
        raise KeyError (unexpected_key_error)

    if set(dic.keys()) != set(expected_dic.keys()):
        key_error = (f''' 
    Invalid key given, format must 
    {helper_send_error(dic=expected_dic)}
    ''')
        logger.error(key_error)
        raise KeyError (key_error)
    
    for key, expected_dtype in expected_dic.items():
        if not isinstance(dic[key], expected_dtype):
            key_dtype_error = (f''' 
                    {key} must be {helper_send_error(dic=expected_dic)},
                    got {type(dic[key]).__name__}
                              ''')
            logger.error(key_dtype_error)
            raise ValueError (key_dtype_error)

def invalid_rule_dict_format_error():
    """Raise an error when the rule dictionary is in the wrong format"""
    error_msg = '''
Invalid rule dictionary format.

Message keys must start with the same prefix as their corresponding threshold key.

Example:

{
    'warn_at': 10,
    'copy_at': 20,
    'block_at': 40,
    'warn_message': '...',
    'copy_message': '...',
    'block_message': '...'
}

Expected relationships:
    warn_at      -> warn_message
    copy_at      -> copy_message
    block_at     -> block_message

Please verify the rule dictionary format.
'''
    logger.error(error_msg)
    raise ValueError (error_msg)

def unsupported_file_format_error(file_path):
    """Raise an error when the file type is not supported"""
    error_msg = '''
Unsuported file type:  {file_path}
Non-csv file are not supported yet
'''
    logger.error(error_msg)
    raise ValueError (error_msg)

def raise_path_not_found_error(file_path):
    """Raise an error when the path is not found"""
    error_msg = f'''
Unable to find file at: {file_path}.
Please provide a valid path.
'''
    logger.error(error_msg)
    raise FileNotFoundError (error_msg)

def raise_dataframe_required_error():
    """Raise an error when the input is a pandas Series instead of a DataFrame"""
    error_msg = """ 
Pandas Series objects are not supported in DataCleaner Ed.02.

Reason:
DataCleaner operations are designed for pandas DataFrames and may rely on:
- multiple columns
- row/column masks
- groupby operations

Convert the Series to a DataFrame before using DataCleaner.

Example:
series.to_frame()
    """
    logger.error(error_msg)
    raise ValueError (error_msg)
if __name__ == '__main__':
    raise_dataframe_required_error()
    print("radhe Krishna")
