# PYTHON CERTIFICATION PROJECT 1: Build a User Configuration Manager

def add_setting(dictionary_settings: dict, tuple_settings:tuple) -> str: 
    """
    Description: The function adds a key:value pair of settings in the general dictionary, if the key is not in the dictionary.

    Parameters: dictionary_settings: (dict), tuple_settings: (tuple)

    Returns: 1 message (depending on the result of validation)
    """

    # setting up key and value pair to the variables and making them lowercase  
    tkey = tuple_settings[0].lower()
    tvalue = tuple_settings[1].lower()
    
    # validating the presence key in the dictionary 
    if tkey in dictionary_settings.keys():
        return f"Setting '{tkey}' already exists! Cannot add a new setting with this name."
    else:
        dictionary_settings[tkey] = tvalue
        return f"Setting '{tkey}' added with value '{tvalue}' successfully!"



def update_setting(dictionary_settings: dict, tuple_settings:tuple) ->  str:
    """
    Description: The function updates a value of setting in the general dictionary, if the key is in the dictionary.

    Parameters: dictionary_settings: (dict), tuple_settings: (tuple)

    Returns: 1 message (depending on the result of validation)
    """

    # setting up key and value pair to the variables and making them lowercase 
    tkey = tuple_settings[0].lower()
    tvalue = tuple_settings[1].lower()

    # validating the presence key in the dictionary
    if tkey in dictionary_settings.keys():
        dictionary_settings[tkey] = tvalue
        return f"Setting '{tkey}' updated to '{tvalue}' successfully!"
    else:
        return f"Setting '{tkey}' does not exist! Cannot update a non-existing setting."

    

def delete_setting(dictionary_settings: dict, setting:str) -> str:
    """
    Description: The function deletes a key:value pair of settings in the general dictionary, if the key is in the dictionary.

    Parameters: dictionary_settings: (dict), setting: (str)

    Returns: 1 message (depending on the result of validation)
    """

    # setting up key to the variable and making it lowercase
    tkey = setting.lower()

    # validating the presence key in the dictionary
    if tkey in dictionary_settings.keys():
        del dictionary_settings[tkey]
        return f"Setting '{tkey}' deleted successfully!"
    else:
        return "Setting not found!"



def view_settings(dictionary_settings: dict) -> str:
    """
    Description: The function displays the all settings from the general dictionary in the readable and user-friendly way.

    Parameters: dictionary_settings: (dict)

    Returns: view: (str)
    """

    # checking if the dictionary is not empty
    if dictionary_settings == {}:
        return 'No settings available.'
        
    view = "Current User Settings:\n"
    # displaying each key:value
    for key in dictionary_settings.keys():
        view += f'{key.capitalize()}: {dictionary_settings[key]}\n'
    return view



# test code dictionary with settings
test_settings = {'brightness': 100}

# other test cases
add_setting({'theme': 'light', 'language': 'English'}, ('THEME', 'dark'))
add_setting({'theme': 'light'}, ('volume', 'high'))

update_setting({'theme': 'light', 'language': 'English'}, ('theme', 'dark'))
update_setting({'theme': 'light'}, ('volume', 'high'))

delete_setting({'theme': 'light', 'language': 'English'}, 'theme')
